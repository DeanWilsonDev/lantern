#ifndef LANTERN_FILES_H
#define LANTERN_FILES_H

/* What Lantern asks the file system that Nox's standard library doesn't answer yet. */

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/* One stat of `path`: when it was last modified (nanoseconds since 1970), its size in bytes and whether it is a
 * directory. Returns 0, or 1 when the path doesn't exist or can't be read, leaving the outputs untouched. */
int32_t lantern_files_stamp(const char* path, int64_t* out_modified_nanoseconds, int64_t* out_size, int32_t* out_is_directory);

#ifdef __cplusplus
}
#endif

#endif
