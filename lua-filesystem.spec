%global luaver %(lua -e 'print(_VERSION)' | cut -d ' ' -f 2)
%global lualibdir %{_libdir}/lua/%{luaver}
%global luapkgdir %{_datadir}/lua/%{luaver}

Name:		lua-filesystem
Version:	1.9.0
Release:	2
Summary:	File system library for Lua
License:	MIT
Group:		Development/Other
URL:		https://github.com/lunarmodules/luafilesystem
# Upstream tags use underscores (v1_9_0).
Source0:	https://github.com/lunarmodules/luafilesystem/archive/refs/tags/v1_9_0.tar.gz#/luafilesystem-%{version}.tar.gz

BuildRequires:	make
BuildRequires:	lua-devel
BuildRequires:	lua
Requires:	lua

%description
LuaFileSystem is a library for accessing directories and file
attributes. Release 2 rebuilds 1.9.0 for Lua %{luaver}. The previous
package shipped a Lua 5.2 module built from the 1.6.2 sources.

%prep
%autosetup -n luafilesystem-1_9_0
# LIB_OPTION is before the objects and LDFLAGS is not on the link line.
sed -i 's|-o src/lfs.so $(OBJS)|-o src/lfs.so $(OBJS) $(LDFLAGS) -llua -lm|' Makefile

%build
%make_build \
	CC=%{__cc} \
	PREFIX=%{_prefix} \
	LUA_VERSION=%{luaver} \
	LUA_LIBDIR=%{lualibdir} \
	CFLAGS="%{optflags} -fPIC -I%{_includedir}"

%install
make install \
	DESTDIR=%{buildroot} \
	PREFIX=%{_prefix} \
	LUA_VERSION=%{luaver} \
	LUA_LIBDIR=%{lualibdir}

%check
export LUA_CPATH="%{buildroot}%{lualibdir}/?.so;;"
lua -e 'require("lfs")'

%files
%doc README.md LICENSE
%{lualibdir}/lfs.so
