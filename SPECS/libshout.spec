%bcond_with     32bit

Name:           libshout
Version:        2.4.6
Release:        1%{?dist}
Summary:        Icecast source streaming library
Summary(ru):    Библиотека источника потока для Icecast

License:        LGPL-2.0-or-later
URL:            https://www.icecast.org/
Source0:        https://downloads.us.xiph.org/releases/libshout/libshout-%{version}.tar.gz

# RU: Fedora не поддерживает ckport: включаем возможность отключения.
# EN: Fedora does not ship ckport: allow disabling ckport database installation.
Patch0001:      https://src.fedoraproject.org/rpms/libshout/raw/rawhide/f/libshout-2.4.3-Allow-disabling-ckport-database-installation.patch

# RU: Системная криптополитика: профиль шифров OpenSSL.
# EN: System crypto policy: OpenSSL cipher profile.
Patch0002:      https://src.fedoraproject.org/rpms/libshout/raw/rawhide/f/libshout-2.4.3-Default-OpenSSL-cipher-list-is-PROFILE-SYSTEM.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  sed

BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(speex)
BuildRequires:  pkgconfig(theora)
BuildRequires:  pkgconfig(vorbis)

%description
libshout is a library for communicating with and sending data to an icecast
server. It handles the socket connection, the timing of the data, and prevents
most bad data from getting to the icecast server.

%description -l ru
libshout — библиотека для связи с сервером Icecast и отправки на него данных.
Она управляет сокет-соединением, синхронизацией потока и предотвращает передачу
большинства некорректных данных на сервер.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The libshout-devel package contains the header files needed for developing
applications that send data to an icecast server.

%description -l ru -n %{name}-devel
Пакет libshout-devel содержит заголовочные файлы, необходимые для разработки
приложений, отправляющих данные на сервер Icecast.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1
autoreconf -fi

%build
mkdir -pv build64
pushd build64
%configure64 \
    --disable-ckport \
    --enable-examples \
    --enable-pkgconfig \
    --disable-silent-rules \
    --enable-shared \
    --enable-speex \
    --disable-static \
    --enable-theora \
    --enable-thread
sed -i -e 's! -shared ! -Wl,--as-needed\0!g' libtool
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 \
    --disable-ckport \
    --enable-examples \
    --enable-pkgconfig \
    --disable-silent-rules \
    --enable-shared \
    --enable-speex \
    --disable-static \
    --enable-theora \
    --enable-thread
sed -i -e 's! -shared ! -Wl,--as-needed\0!g' libtool
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif
find %{buildroot} -type f -name '*.la' -delete

# RU: Документация берется из исходников через %doc; удаляем автосозданный %_docdir из install.
# EN: Documentation is shipped via %doc from sources; drop any auto-created %_docdir from install.
rm -rf %{buildroot}%{_docdir}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc NEWS README
%{_bindir}/shout
%{_libdir}/libshout.so.3{,.*}
%{_mandir}/*/shout.*

%files devel
%doc examples/*.c doc/*.xml
%{_datadir}/aclocal/shout.m4
%{_includedir}/shout/
%{_libdir}/libshout.so
%{_libdir}/pkgconfig/shout.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
