#
# Conditional build:
%bcond_without	python3		# CPython 3.x module

# see m4/${libname}.m4 />= for required version of particular library
%define		libcdata_ver	20230108
%define		libcerror_ver	20120425
%define		libcnotify_ver	20120425
%define		libcthreads_ver	20160404
Summary:	Library to support Windows NT specific formats
Summary(pl.UTF-8):	Biblioteka wspierająca formaty specyficzne dla Windows NT
Name:		libfwnt
Version:	20260602
Release:	3
License:	LGPL v3+
Group:		Libraries
#Source0Download: https://github.com/libyal/libfwnt/releases
Source0:	https://github.com/libyal/libfwnt/releases/download/%{version}/%{name}-alpha-%{version}.tar.gz
# Source0-md5:	5430bd45fdac32036f16fabd027c1c9a
URL:		https://github.com/libyal/libfwnt/
BuildRequires:	autoconf >= 2.71
BuildRequires:	automake >= 1.6
BuildRequires:	gettext-tools >= 0.21
BuildRequires:	libcdata-devel >= %{libcdata_ver}
BuildRequires:	libcerror-devel >= %{libcerror_ver}
BuildRequires:	libcnotify-devel >= %{libcnotify_ver}
BuildRequires:	libcthreads-devel >= %{libcthreads_ver}
BuildRequires:	libtool >= 2:2
BuildRequires:	pkgconfig
%{?with_python3:BuildRequires:	python3-devel >= 1:3.2}
BuildRequires:	rpm-pythonprov
Requires:	libcdata%{?_isa} >= %{libcdata_ver}
Requires:	libcerror%{?_isa} >= %{libcerror_ver}
Requires:	libcnotify%{?_isa} >= %{libcnotify_ver}
Requires:	libcthreads%{?_isa} >= %{libcthreads_ver}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
libfwnt is a library to support Windows NT specific formats.

%description -l pl.UTF-8
libfwnt to biblioteka wspierająca formaty specyficzne dla Windows NT.

%package devel
Summary:	Header files for libfwnt library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libfwnt
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libcdata-devel%{?_isa} >= %{libcdata_ver}
Requires:	libcerror-devel%{?_isa} >= %{libcerror_ver}
Requires:	libcnotify-devel%{?_isa} >= %{libcnotify_ver}
Requires:	libcthreads-devel%{?_isa} >= %{libcthreads_ver}

%description devel
Header files for libfwnt library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libfwnt.

%package static
Summary:	Static libfwnt library
Summary(pl.UTF-8):	Statyczna biblioteka libfwnt
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static libfwnt library.

%description static -l pl.UTF-8
Statyczna biblioteka libfwnt.

%package -n python3-pyfwnt
Summary:	Python 3 interface to libfwnt
Summary(pl.UTF-8):	Interfejs Pythona 3 do libfwnt
Group:		Libraries/Python
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description -n python3-pyfwnt
Python 3 interface to libfwnt.

%description -n python3-pyfwnt -l pl.UTF-8
Interfejs Pythona 3 do libfwnt.

%prep
%setup -q

%build
%{__gettextize}
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	PYTHON=%{__python3} \
	PYTHON_CONFIG=/usr/bin/python3-config \
	%{?with_python3:--enable-python}

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libfwnt.la

%if %{with python3}
%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/pyfwnt.{la,a}
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README
%{_libdir}/libfwnt.so.*.*.*
%ghost %{_libdir}/libfwnt.so.1

%files devel
%defattr(644,root,root,755)
%{_libdir}/libfwnt.so
%{_includedir}/libfwnt
%{_includedir}/libfwnt.h
%{_pkgconfigdir}/libfwnt.pc
%{_mandir}/man3/libfwnt.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libfwnt.a

%if %{with python3}
%files -n python3-pyfwnt
%defattr(644,root,root,755)
%{py3_sitedir}/pyfwnt.cpython-*.so
%endif
