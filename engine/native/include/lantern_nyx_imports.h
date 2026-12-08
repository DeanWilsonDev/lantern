#ifndef LANTERN_NYX_IMPORTS_H
#define LANTERN_NYX_IMPORTS_H

/* How a game's Nyx runtime finds the files its imports name. */

#include <nyx/nyx.h>

#ifdef __cplusplus
extern "C" {
#endif

/* Indexes the runtime's import search paths once, on the next load, and again only after a search path is added,
 * instead of walking every search path on every load and scope. A game's files don't change while its runtime lives:
 * an edited script restarts the game with a new runtime. */
void lantern_nyx_index_imports_once(nyx_runtime* runtime);

#ifdef __cplusplus
}
#endif

#endif
