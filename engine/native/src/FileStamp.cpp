#include "lantern_files.h"

#include <sys/stat.h>
#include <sys/types.h>

extern "C" int32_t lantern_files_stamp(const char* path, int64_t* out_modified_nanoseconds, int64_t* out_size, int32_t* out_is_directory) {
    if (path == nullptr || out_modified_nanoseconds == nullptr || out_size == nullptr || out_is_directory == nullptr) {
        return 1;
    }
#ifdef _WIN32
    struct _stat64 status {};
    if (_stat64(path, &status) != 0) {
        return 1;
    }
    *out_modified_nanoseconds = static_cast<int64_t>(status.st_mtime) * 1000000000;
    *out_is_directory = (status.st_mode & _S_IFDIR) != 0 ? 1 : 0;
#else
    struct stat status {};
    if (stat(path, &status) != 0) {
        return 1;
    }
#if defined(__APPLE__)
    const struct timespec modified = status.st_mtimespec;
#else
    const struct timespec modified = status.st_mtim;
#endif
    *out_modified_nanoseconds = static_cast<int64_t>(modified.tv_sec) * 1000000000 + static_cast<int64_t>(modified.tv_nsec);
    *out_is_directory = S_ISDIR(status.st_mode) ? 1 : 0;
#endif
    *out_size = static_cast<int64_t>(status.st_size);
    return 0;
}
