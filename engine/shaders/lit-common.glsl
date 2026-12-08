// The lit fragment shader's declarations and lighting functions: everything lit.frag had before its main, shared by lit.frag
// and every material graph's generated shader. A fragment shader includes this, then defines SurfaceOf, then includes
// lit-main.glsl. See lit.frag's header for how the lighting works.
const float PI = 3.14159265359;
// Must match MAX_LOCAL_LIGHTS in RenderWorld.nox.
const int MAX_LOCAL_LIGHTS = 8;

// The draw's texture, or the 1x1 white texture when it has none, with the sampler matching its filter and wrap.
layout(set = 2, binding = 0) uniform sampler2D albedo_texture;
// The sun's shadow map: three cascades side by side. A shadow sampler compares the reference depth it is given with the
// stored depth and returns 1 where the reference is nearer (lit) and 0 where it is farther (in shadow), blending the
// four nearest texels' answers, which smooths the edge by up to one texel.
layout(set = 2, binding = 1) uniform sampler2DShadow sun_shadow_map;
// The local lights' shadow map: tiles in a grid, one per spot light and six per point light.
layout(set = 2, binding = 2) uniform sampler2DShadow local_shadow_map;
// The draw's normal map: tangent-space normals stored as colours (0.5, 0.5, 1 is flat). Bound for every draw; the white
// texture stands in when there is none, and material.surface.z (the strength) is 0 so it is never read.
layout(set = 2, binding = 3) uniform sampler2D normal_texture;

// Slot 0, pushed once per frame: LightUniforms in GpuUniforms.nox (288 bytes).
layout(set = 3, binding = 0) uniform LightUniforms {
    // Unit vector from the surface towards the sun.
    vec4 direction_to_light;
    vec4 light_color;
    // Sky light, for surfaces facing up.
    vec4 ambient_color;
    // Ground light, for surfaces facing down.
    vec4 ground_ambient_color;
    vec4 fog_color;
    // x: fog start distance, y: fog end distance.
    vec4 fog_and_output;
    // The sky that lights the scene: its colour straight up, at the horizon and straight down.
    vec4 sky_zenith;
    vec4 sky_horizon;
    vec4 sky_ground;
    // x: how much of the ambient light comes from the sky instead of the flat sky and ground pair (0 to 1), y: how
    // bright that sky light is.
    vec4 sky_strength_and_intensity;
    // xyz: the camera's position, w: seconds since the game or editor started, wrapped every hour (a material's mat_time).
    vec4 camera_position;
    // The cutaway (see CutawayReach below). xyz: the point kept in view, w: the hole's radius there.
    vec4 cutaway_focus;
    // x: how open the hole is (0 none, 1 full), y: the floor height nothing below is cut, z: how far before the focus the
    // cut stops.
    vec4 cutaway_shape;
    // The ink colour of the hole's edge and the paper colour it is washed towards, linear RGB.
    vec4 cutaway_ink;
    vec4 cutaway_paper;
    // Inked shading (see BandedLight and PenHatching below). x: 1 when on, y: how many bands, z: how soft the step between
    // two bands is, as a fraction of a band, w: how far shadows move to the shadow hue.
    vec4 inked_shading;
    // rgb: the shadow hue, linear RGB, w: how dark the hatching lines are (0 for none).
    vec4 shadow_tint_and_hatch;
    // rgb: the hatching's ink, linear RGB, w: the space between hatching lines, in metres.
    vec4 hatch_ink_and_spacing;
} light;

// Slot 1, pushed once per draw: the draw's tint and material (MaterialUniforms in GpuUniforms.nox, 96 bytes).
layout(set = 3, binding = 1) uniform MaterialUniforms {
    vec4 color;
    // x: metallic, y: roughness, z: normal map strength (0 when the draw has no normal map), w: wetness (0 dry, 1 soaked).
    vec4 surface;
    // rgb: light the surface gives off, w: how much of a wet upward-facing surface is puddles (0 to 1).
    vec4 emissive;
    // A material graph's parameters (its mat_param nodes), four to a vec4 in slot order; zero for a draw without a graph.
    vec4 parameters[2];
    // x: 1 when the cutaway may take this draw away (DrawItem.cutaway), else 0. y: the draw's ink outline weight
    // (DrawItem.inkWeight). z: 1 when a blending pipeline draws it (a translucent material), else 0. w: how much of the draw
    // is still left out while it fades in (1 - DrawItem.appear), 0 once it is fully drawn.
    vec4 flags;
} material;

// One local light, four vec4s (GpuUniforms.nox, `LocalLightUniforms`).
struct LocalLight {
    // xyz: position, w: range.
    vec4 position_and_range;
    // rgb: colour times strength, w: 0 for a point light and 1 for a spot light.
    vec4 color_and_kind;
    // xyz: the way a spot light points, w: cosine of its outer cone angle.
    vec4 direction_and_outer_cosine;
    // x: cosine of the inner cone angle, y: the index of its first shadow tile or -1 when it casts no shadow, z: the
    // world size of one texel of its shadow map one unit away.
    vec4 cone;
};

// Slot 2, pushed once per frame: the local lights.
layout(set = 3, binding = 2) uniform LocalLightUniforms {
    // x: how many of the lights below are used.
    vec4 header;
    LocalLight lights[MAX_LOCAL_LIGHTS];
} locals;

// Slot 3, pushed once per frame: where the shadow maps came from (ShadowUniforms in GpuShadows.nox, 1024 bytes).
layout(set = 3, binding = 3) uniform ShadowUniforms {
    // The light view-projection matrix of each tile of the local shadow map.
    mat4 local_tile_matrices[12];
    // The same for each of the sun's three cascades.
    mat4 cascade_matrices[3];
    // x, y, z: where each cascade ends, as a distance along the camera's forward vector. w: 1 when the sun casts shadows.
    vec4 cascade_ends;
    // x, y, z: the world size of one texel of each cascade. w: how many texels to push a surface along its normal.
    vec4 cascade_texels;
    // xyz: the way the camera looks. w: the depth bias, in the light's depth units.
    vec4 camera_forward_and_bias;
    // x: the filter's radius in texels, y: how many lookups it makes, z: the fraction of a cascade, from its end, over which it
    // blends into the next (0 for a hard switch).
    vec4 filter_radius_samples_blend;
} shadows;

// Interpolated from lit.vert's outputs.
layout(location = 0) in vec3 world_position;
layout(location = 1) in vec3 world_normal;
layout(location = 2) in vec2 surface_uv;
layout(location = 3) in vec4 surface_color;

// The colour written to the colour target. Its alpha is the draw's ink outline weight for an opaque draw, which
// composite.frag reads to scale the outline (docs/ink-outlines.md), and the opacity for a translucent one, which blends.
layout(location = 0) out vec4 output_color;
// The surface buffer's pixel: normal, roughness and reflectance, for the screen-space reflection pass (surface-common.glsl).
layout(location = 1) out vec4 output_surface;

// The GGX normal distribution: how much of the surface's microscopic mirrors face along the half vector. Rougher
// surfaces (larger alpha) spread it out, giving a broad dim highlight.
float DistributionGgx(float normal_dot_half, float alpha) {
    float alpha_squared = alpha * alpha;
    float denominator = normal_dot_half * normal_dot_half * (alpha_squared - 1.0) + 1.0;
    return alpha_squared / (PI * denominator * denominator);
}

// Smith's visibility term, the height-correlated form: the fraction of the microfacets that neither shadow nor mask
// each other, already divided by the 4 * dot(n, l) * dot(n, v) the specular formula needs.
float VisibilitySmith(float normal_dot_light, float normal_dot_view, float alpha) {
    float smith_view = normal_dot_light * mix(normal_dot_view, 1.0, alpha);
    float smith_light = normal_dot_view * mix(normal_dot_light, 1.0, alpha);
    return 0.5 / max(smith_view + smith_light, 0.0001);
}

// Schlick's approximation of Fresnel: reflectance grows from f0 (looking straight at the surface) to 1 (grazing).
vec3 FresnelSchlick(float view_dot_half, vec3 f0) {
    return f0 + (1.0 - f0) * pow(clamp(1.0 - view_dot_half, 0.0, 1.0), 5.0);
}

// The colour one light adds at this pixel: its radiance times the surface's response, times cos(angle of incidence).
vec3 EvaluateLight(vec3 normal, vec3 view, vec3 to_light, vec3 radiance, vec3 diffuse_color, vec3 f0, float alpha) {
    float normal_dot_light = max(dot(normal, to_light), 0.0);
    if (normal_dot_light <= 0.0) {
        return vec3(0.0);
    }
    vec3 half_vector = normalize(view + to_light);
    float normal_dot_view = max(dot(normal, view), 0.0001);
    float normal_dot_half = max(dot(normal, half_vector), 0.0);
    float view_dot_half = max(dot(view, half_vector), 0.0);
    vec3 fresnel = FresnelSchlick(view_dot_half, f0);
    vec3 specular = DistributionGgx(normal_dot_half, alpha) * VisibilitySmith(normal_dot_light, normal_dot_view, alpha) * fresnel;
    // What the surface reflects as a highlight it doesn't also scatter as diffuse light.
    vec3 diffuse = (1.0 - fresnel) * diffuse_color / PI;
    // See the file's header for the pi.
    return (diffuse + specular) * PI * radiance * normal_dot_light;
}

// How much of a local light's strength reaches a point `distance_to_light` away: the inverse-square law, with a smooth
// window that takes it to exactly zero at the light's range so a light can be skipped beyond it. The +1 keeps the
// value finite right at the light.
float DistanceAttenuation(float distance_to_light, float range) {
    float ratio = distance_to_light / max(range, 0.0001);
    float window = clamp(1.0 - ratio * ratio * ratio * ratio, 0.0, 1.0);
    return window * window / (distance_to_light * distance_to_light + 1.0);
}

// The sun's tiles sit side by side: 3 across.
const float SUN_CASCADE_COUNT = 3.0;
// The local tiles form a grid 6 across and 2 down. Must match LOCAL_SHADOW_COLUMNS and LOCAL_SHADOW_ROWS.
const float LOCAL_COLUMNS = 6.0;
const float LOCAL_ROWS = 2.0;

// Reads a shadow map around `uv` with a soft filter. The shadow sampler already smooths a lookup over four texels, so one
// lookup is a little soft. This takes many, spread over a disc `filter_radius` texels wide, and averages them: the edge of
// a shadow fades across the disc, which is what a penumbra is. The lookups are placed on a sunflower spiral (each one
// turned by the golden angle from the last, so they cover the disc evenly), and the whole spiral is turned by a different
// angle in every pixel. That trades the regular banding a fixed pattern leaves for a fine noise the eye ignores.
// `tile_minimum` and `tile_maximum` fence the lookups inside the pixel's own tile, so they never read a neighbouring
// tile's depths.
float InterleavedGradientNoise(vec2 pixel) {
    return fract(52.9829189 * fract(dot(pixel, vec2(0.06711056, 0.00583715))));
}

float FilteredShadow(sampler2DShadow shadow_map, vec2 uv, float reference_depth, vec2 texel, vec2 tile_minimum, vec2 tile_maximum) {
    float radius = shadows.filter_radius_samples_blend.x;
    int sample_count = int(shadows.filter_radius_samples_blend.y);
    float turn = InterleavedGradientNoise(gl_FragCoord.xy) * 6.2831853;
    float lit_amount = 0.0;
    for (int sample_index = 0; sample_index < sample_count; sample_index++) {
        float ring = sqrt((float(sample_index) + 0.5) / float(sample_count)) * radius;
        float angle = float(sample_index) * 2.3999632 + turn;
        vec2 sample_uv = clamp(uv + vec2(cos(angle), sin(angle)) * ring * texel, tile_minimum + texel * 0.5, tile_maximum - texel * 0.5);
        lit_amount += texture(shadow_map, vec3(sample_uv, reference_depth));
    }
    return lit_amount / float(sample_count);
}

// How much of the sun reaches this pixel through one cascade: 1 fully lit, 0 fully shadowed. The pixel is moved a little way
// along its normal first. Without that push a surface can shadow itself, speckling it with "acne", because the map's
// texels are coarser than the surface. A pixel outside the cascade's picture is lit.
float CascadeShadow(int cascade, vec3 position, vec3 normal) {
    vec3 pushed = position + normal * (shadows.cascade_texels[cascade] * shadows.cascade_texels.w);
    vec4 clip = shadows.cascade_matrices[cascade] * vec4(pushed, 1.0);
    // Clip space has +y up and texture space has +y down.
    vec2 tile_uv = vec2(clip.x * 0.5 + 0.5, 0.5 - clip.y * 0.5);
    if (clip.z > 1.0 || tile_uv.x < 0.0 || tile_uv.x > 1.0 || tile_uv.y < 0.0 || tile_uv.y > 1.0) {
        return 1.0;
    }
    vec2 atlas_uv = vec2((float(cascade) + tile_uv.x) / SUN_CASCADE_COUNT, tile_uv.y);
    vec2 texel = 1.0 / vec2(textureSize(sun_shadow_map, 0));
    vec2 tile_minimum = vec2(float(cascade) / SUN_CASCADE_COUNT, 0.0);
    vec2 tile_maximum = vec2(float(cascade + 1) / SUN_CASCADE_COUNT, 1.0);
    return FilteredShadow(sun_shadow_map, atlas_uv, clip.z - shadows.camera_forward_and_bias.w, texel, tile_minimum, tile_maximum);
}

// How much of the sun reaches this pixel: 1 fully lit, 0 fully shadowed. Picks the cascade by how far the pixel is from the
// camera. Near the end of a cascade it also looks the pixel up in the next one and blends the two, so the switch isn't a
// visible line; the last cascade fades out to "no shadow" the same way instead of stopping at its edge.
float SunShadow(vec3 position, vec3 normal) {
    if (shadows.cascade_ends.w < 0.5) {
        return 1.0;
    }
    float view_depth = dot(position - light.camera_position.xyz, shadows.camera_forward_and_bias.xyz);
    int cascade = 3;
    if (view_depth < shadows.cascade_ends.x) {
        cascade = 0;
    } else if (view_depth < shadows.cascade_ends.y) {
        cascade = 1;
    } else if (view_depth < shadows.cascade_ends.z) {
        cascade = 2;
    }
    if (cascade > 2) {
        return 1.0;
    }
    float shadow = CascadeShadow(cascade, position, normal);
    float blend_fraction = shadows.filter_radius_samples_blend.z;
    if (blend_fraction > 0.0) {
        float cascade_end = shadows.cascade_ends[cascade];
        float blend = smoothstep(cascade_end * (1.0 - blend_fraction), cascade_end, view_depth);
        if (blend > 0.0) {
            float neighbour = cascade < 2 ? CascadeShadow(cascade + 1, position, normal) : 1.0;
            shadow = mix(shadow, neighbour, blend);
        }
    }
    return shadow;
}

// How much of a local light reaches this pixel. A spot light has one tile. A point light has six, one per face of a cube
// around it, and the face is the axis along which the pixel is farthest from the light: +x, -x, +y, -y, +z, -z in tile
// order. A perspective shadow map's texels cover more world the farther they are, so the normal push grows with distance.
float LocalShadow(LocalLight local, vec3 position, vec3 normal, vec3 light_to_position, float distance_to_light) {
    int tile = int(local.cone.y);
    if (tile < 0) {
        return 1.0;
    }
    if (local.color_and_kind.w < 0.5) {
        vec3 magnitude = abs(light_to_position);
        int face = 5;
        if (magnitude.x >= magnitude.y && magnitude.x >= magnitude.z) {
            face = light_to_position.x > 0.0 ? 0 : 1;
        } else if (magnitude.y >= magnitude.z) {
            face = light_to_position.y > 0.0 ? 2 : 3;
        } else {
            face = light_to_position.z > 0.0 ? 4 : 5;
        }
        tile += face;
    }
    vec3 pushed = position + normal * (distance_to_light * local.cone.z * 2.0);
    vec4 clip = shadows.local_tile_matrices[tile] * vec4(pushed, 1.0);
    float reference_depth = clip.z / clip.w;
    vec2 tile_uv = vec2(clip.x / clip.w * 0.5 + 0.5, 0.5 - clip.y / clip.w * 0.5);
    if (clip.w <= 0.0 || reference_depth > 1.0 || tile_uv.x < 0.0 || tile_uv.x > 1.0 || tile_uv.y < 0.0 || tile_uv.y > 1.0) {
        return 1.0;
    }
    float column = float(tile % 6);
    float row = float(tile / 6);
    vec2 atlas_uv = vec2((column + tile_uv.x) / LOCAL_COLUMNS, (row + tile_uv.y) / LOCAL_ROWS);
    vec2 texel = 1.0 / vec2(textureSize(local_shadow_map, 0));
    vec2 tile_minimum = vec2(column / LOCAL_COLUMNS, row / LOCAL_ROWS);
    vec2 tile_maximum = vec2((column + 1.0) / LOCAL_COLUMNS, (row + 1.0) / LOCAL_ROWS);
    return FilteredShadow(local_shadow_map, atlas_uv, reference_depth - 0.0001, texel, tile_minimum, tile_maximum);
}

// Bends the surface normal by a tangent-space normal from a map. The mesh has no tangents, so the tangent frame comes from
// how position and uv change from pixel to pixel (a "cotangent frame"). The map's green channel points up the image.
vec3 PerturbNormal(vec3 surface_normal, vec3 position, vec2 uv, vec3 tangent_space, float strength) {
    vec3 position_dx = dFdx(position);
    vec3 position_dy = dFdy(position);
    vec2 uv_dx = dFdx(uv);
    vec2 uv_dy = dFdy(uv);
    vec3 perpendicular_y = cross(position_dy, surface_normal);
    vec3 perpendicular_x = cross(surface_normal, position_dx);
    vec3 tangent = perpendicular_y * uv_dx.x + perpendicular_x * uv_dy.x;
    vec3 bitangent = -(perpendicular_y * uv_dx.y + perpendicular_x * uv_dy.y);
    float scale = inversesqrt(max(max(dot(tangent, tangent), dot(bitangent, bitangent)), 1e-12));
    vec3 scaled = vec3(tangent_space.xy * strength, tangent_space.z);
    if (dot(scaled, scaled) < 1e-12) {
        return surface_normal;
    }
    vec3 bent = normalize(scaled);
    return normalize(tangent * scale * bent.x + bitangent * scale * bent.y + surface_normal * bent.z);
}

// A pseudo-random number between 0 and 1 for a point on an integer grid. The fract/dot trick needs no texture and no
// integer maths, and is good enough for noise the eye reads as irregular blobs.
float HashGrid(vec2 cell) {
    return fract(sin(dot(cell, vec2(127.1, 311.7))) * 43758.5453);
}

// Smooth value noise: the hash at the four grid corners around `point`, blended with a smoothstep curve so the result has no
// visible grid lines. Between 0 and 1.
float ValueNoise(vec2 point) {
    vec2 cell = floor(point);
    vec2 within = fract(point);
    vec2 blend = within * within * (3.0 - 2.0 * within);
    float low = mix(HashGrid(cell), HashGrid(cell + vec2(1.0, 0.0)), blend.x);
    float high = mix(HashGrid(cell + vec2(0.0, 1.0)), HashGrid(cell + vec2(1.0, 1.0)), blend.x);
    return mix(low, high, blend.y);
}

// How much of the surface at `position` is puddle, 0 (dry) to 1 (open water). Two octaves of noise over the ground plane
// make blobs a few metres across with a ragged edge; `coverage` (0 to 1) says how much of the ground they fill by moving
// the cut-off, and the short smoothstep keeps the water's edge crisp but not aliased. Only surfaces facing nearly straight up
// can hold water, so walls and slopes get none.
float PuddleMask(vec3 position, float up_facing, float coverage) {
    if (coverage <= 0.0) {
        return 0.0;
    }
    float blobs = ValueNoise(position.xz * 0.45) * 0.65 + ValueNoise(position.xz * 1.3 + 17.0) * 0.35;
    float level = 1.0 - coverage * 0.75;
    return smoothstep(level, level + 0.06, blobs) * smoothstep(0.88, 0.98, up_facing);
}

#include "material-surface.glsl"

// The cutaway: a hole through the walls, roofs and trees that stand between the camera and the player, so the
// player is never lost behind them. Only draws the game marks (material.flags.x) are cut, and only where they are in front
// of the focus point.
//
// The hole is a cone with its tip at the camera and its axis through the focus. Its radius grows with distance from the
// camera, so on screen it is a circle of the same size whether the wall is near the player or near the camera. The cut is
// measured as a "reach": how far a point is from the cone's axis in units of the cone's radius there, so below 1 is inside
// the hole, 1 is its edge, and beyond 1 is outside it. Everything else here reads that one number.
//
// The edge is drawn to look like an illustrated cutaway rather than a clean digital fade:
// - the boundary wobbles by a value noise in world space, so it is ragged like a hand-cut edge and stays put on the wall as
//   the camera moves instead of crawling over it;
// - just outside it, an ink line whose thickness varies with another noise, so it reads as a pen stroke;
// - beyond the line, a wash towards the paper colour that fades out, with faint diagonal hatching in it.

// A number from 0 to 1 for each whole-numbered point in space, the same every frame.
float CutawayHash(vec3 cell) {
    return fract(sin(dot(cell, vec3(127.1, 311.7, 74.7))) * 43758.5453);
}

// Smooth value noise: the hashes of the eight corners of the cell around the point, blended with an eased curve.
float CutawayNoise(vec3 point) {
    vec3 cell = floor(point);
    vec3 within = fract(point);
    vec3 eased = within * within * (3.0 - 2.0 * within);
    float bottom_near = mix(CutawayHash(cell), CutawayHash(cell + vec3(1.0, 0.0, 0.0)), eased.x);
    float bottom_far = mix(CutawayHash(cell + vec3(0.0, 0.0, 1.0)), CutawayHash(cell + vec3(1.0, 0.0, 1.0)), eased.x);
    float top_near = mix(CutawayHash(cell + vec3(0.0, 1.0, 0.0)), CutawayHash(cell + vec3(1.0, 1.0, 0.0)), eased.x);
    float top_far = mix(CutawayHash(cell + vec3(0.0, 1.0, 1.0)), CutawayHash(cell + vec3(1.0, 1.0, 1.0)), eased.x);
    return mix(mix(bottom_near, bottom_far, eased.z), mix(top_near, top_far, eased.z), eased.y);
}

const float CUTAWAY_OUTSIDE = 1000000.0;

// The point's reach (see above), with the ragged wobble added. CUTAWAY_OUTSIDE for a point the cut can't touch: behind
// the camera, past the focus, or below the floor.
float CutawayReach(vec3 position) {
    float strength = light.cutaway_shape.x;
    vec3 camera = light.camera_position.xyz;
    vec3 to_focus = light.cutaway_focus.xyz - camera;
    float focus_distance = length(to_focus);
    if (strength <= 0.0 || focus_distance < 0.001) {
        return CUTAWAY_OUTSIDE;
    }
    vec3 axis = to_focus / focus_distance;
    float along = dot(position - camera, axis);
    if (along <= 0.0) {
        return CUTAWAY_OUTSIDE;
    }
    // The game eases the strength to open and close the hole like an iris, so it grows from nothing instead of popping.
    float radius = max(light.cutaway_focus.w * strength * along / focus_distance, 0.0001);
    float sideways = length(position - camera - axis * along) / radius;
    // The cut closes over a short distance before the focus, so a wall right beside the player stays whole.
    float close_length = max(light.cutaway_focus.w * 0.5, 0.05);
    float closing = 1.0 + (along - (focus_distance - light.cutaway_shape.z)) / close_length;
    // The same for the floor: the last 15 cm above it close the hole too, so its bottom edge gets an inked line.
    float flooring = 1.0 + (light.cutaway_shape.y - position.y) / 0.15;
    float reach = max(sideways, max(closing, flooring));
    // Two scales of wobble: a slow one that makes the hole's outline uneven, and a fine one that roughens it like a torn edge.
    float wobble = (CutawayNoise(position * 1.2) - 0.5) * 0.4 + (CutawayNoise(position * 7.0) - 0.5) * 0.12;
    return reach + wobble;
}

// The lit colour of a pixel just outside the hole, drawn over with the edge: the ink line, then the paper wash and hatching.
vec3 CutawayEdge(vec3 lit, float reach, vec3 position) {
    float beyond = reach - 1.0;
    // How much the reach changes across one pixel, taken before any branch so neighbouring pixels agree on it.
    float pixel = clamp(fwidth(reach), 0.0001, 0.5);
    if (beyond > 0.4) {
        return lit;
    }
    // The paper wash keeps the surface's brightness, with a floor so a rim of paper still shows round a hole in the dark.
    float brightness = dot(lit, vec3(0.2126, 0.7152, 0.0722));
    float wash = (1.0 - smoothstep(0.0, 0.4, beyond)) * 0.6;
    vec3 washed = mix(lit, light.cutaway_paper.rgb * max(brightness * 1.2, 0.05), wash);
    // Hatching: thin diagonal pen lines on the screen, every five pixels, in the washed band only.
    float hatch_line = 1.0 - smoothstep(0.3, 1.1, abs(mod(gl_FragCoord.x - gl_FragCoord.y, 5.0) - 2.5));
    washed = mix(washed, light.cutaway_ink.rgb, 0.35 * hatch_line * wash);
    // The pen stroke: thinner and thicker along its length, anti-aliased over one pixel.
    float stroke_width = 0.035 * (0.4 + 1.4 * CutawayNoise(position * 9.0));
    float stroke = 1.0 - smoothstep(stroke_width - pixel, stroke_width + pixel, beyond);
    // A second, fainter stroke just outside the first, drifting nearer and further and stopping in places, the way a hand
    // goes round an outline twice.
    float second_offset = 0.085 + 0.05 * (CutawayNoise(position * 2.3 + vec3(17.0)) - 0.5);
    float second_width = 0.012 * (0.5 + CutawayNoise(position * 11.0 + vec3(5.0)));
    float second = 1.0 - smoothstep(second_width - pixel, second_width + pixel, abs(beyond - second_offset));
    second *= 0.6 * smoothstep(0.35, 0.5, CutawayNoise(position * 3.1 + vec3(9.0)));
    return mix(washed, light.cutaway_ink.rgb, max(0.92 * stroke, second));
}


// Inked shading: the light a surface gets from one light, laid down in a few flat bands like paint instead of a smooth
// ramp. `amount` is the light's share at this point before banding, 0 to 1 (the cosine of its angle times its shadow and
// falloff); the band it rounds to is returned. The steps between bands are soft over `softness` of a band, so their edges
// are clean lines rather than stair-steps, and rounding (rather than flooring) keeps the picture's overall brightness.
float BandedLight(float amount) {
    float bands = light.inked_shading.y;
    float softness = max(light.inked_shading.z, 0.001);
    float scaled = clamp(amount, 0.0, 1.0) * bands;
    float whole_bands = floor(scaled);
    float step_up = smoothstep(0.5 - softness, 0.5 + softness, scaled - whole_bands);
    return min((whole_bands + step_up) / bands, 1.0);
}

// What to scale a light's radiance by so EvaluateLight, which multiplies by the cosine itself, gives the banded amount:
// the band over the cosine. `share` is the rest of the light's amount at this point (its shadow and falloff).
float BandedScale(float normal_dot_light, float share) {
    if (light.inked_shading.x < 0.5) {
        return share;
    }
    return BandedLight(normal_dot_light * share) / max(normal_dot_light, 0.0001);
}

// Warm shadows: the light that reaches the unlit side (the ambient and sky light) moved towards the shadow hue by how deep
// the shade is, keeping its brightness, so shadows read as warm ink wash instead of grey.
vec3 WarmShadow(vec3 ambient_lit, float shade) {
    if (light.inked_shading.x < 0.5) {
        return ambient_lit;
    }
    vec3 hue = max(light.shadow_tint_and_hatch.rgb, vec3(0.0001));
    hue /= max(dot(hue, vec3(0.2126, 0.7152, 0.0722)), 0.0001);
    float brightness = dot(ambient_lit, vec3(0.2126, 0.7152, 0.0722));
    vec3 tinted = mix(ambient_lit, brightness * hue, 0.8);
    return mix(ambient_lit, tinted, light.inked_shading.w * shade);
}

// One set of pen lines: parallel lines across a surface, on the plane it faces most (so a wall's lines run up it and a
// floor's lie across it), anchored to the world so they stay put as the camera moves. `angle` turns the lines within that
// plane. Each line wobbles a little and thins along its length like a pen stroke. Returns how much of this pixel the lines
// cover, 0 to 1; where they would be closer than about three pixels on screen they fade to their average cover, an even
// tone, instead of shimmering.
float PenLines(vec3 position, vec3 normal, float spacing, float angle, float width) {
    vec3 facing = abs(normal);
    vec2 plane = facing.y > max(facing.x, facing.z) ? position.xz : (facing.x > facing.z ? position.zy : position.xy);
    vec2 across = vec2(cos(angle), sin(angle));
    float wobble = (CutawayNoise(position * (0.5 / spacing)) - 0.5) * 0.3;
    float coordinate = dot(plane, across) / spacing + wobble;
    float pixel = max(fwidth(coordinate), 0.0001);
    float thickness = width * (0.6 + 0.8 * CutawayNoise(position * (1.5 / spacing) + vec3(3.0)));
    float distance_to_line = abs(fract(coordinate) - 0.5);
    float line = 1.0 - smoothstep(thickness - pixel, thickness + pixel, distance_to_line);
    float even_tone = thickness * 2.0;
    return mix(line, even_tone, smoothstep(0.2, 0.35, pixel));
}

// Pen hatching over the shaded side: one set of lines once a point gets less than half the light, a second set crossing
// it in the deepest shade. `shade` is how far from full light this point is, 0 to 1. The lines are drawn in the hatching ink, but never
// lighter than the surface under them, so they still darken a scene lit only by night.
vec3 PenHatching(vec3 lit, vec3 position, vec3 normal, float shade) {
    float strength = light.shadow_tint_and_hatch.w;
    if (light.inked_shading.x < 0.5 || strength <= 0.0 || shade <= 0.45) {
        return lit;
    }
    float spacing = light.hatch_ink_and_spacing.w;
    float first = PenLines(position, normal, spacing, 0.785, 0.09) * smoothstep(0.45, 0.6, shade);
    float second = PenLines(position, normal, spacing * 1.1, -0.785, 0.06) * smoothstep(0.85, 0.95, shade) * 0.7;
    float cover = max(first, second) * strength;
    vec3 ink = min(light.hatch_ink_and_spacing.rgb, lit * 0.45);
    return mix(lit, ink, cover);
}

// A draw fading in (DrawItem.appear) is drawn as if the cutaway were closing over it: it comes in as patches with the
// cutaway's ragged inked edge and paper wash (CutawayEdge), growing until the whole draw is there. `shown` is how far it has
// faded in, 0 to 1. The patches follow a value noise in world space, so they stay put on the mesh while it fades. Returns a
// reach in the cutaway's terms: below 1 is not drawn yet, near 1 is the inked edge, and from 1.4 on the surface is untouched.
float AppearReach(vec3 position, float shown) {
    float patches = CutawayNoise(position * 1.2) * 0.75 + CutawayNoise(position * 7.0) * 0.25;
    float grown = mix(-0.25, 1.25, clamp(shown, 0.0, 1.0));
    return 1.0 + (grown - patches) * 2.0;
}
