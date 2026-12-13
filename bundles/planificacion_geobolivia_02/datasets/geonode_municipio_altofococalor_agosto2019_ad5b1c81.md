---
type: "Dataset"
title: "Mayor Cantidad de Focos de Calor registrados por Municipios mes de Agosto Departamento de Santa Cruz, Bolivia (2019)"
description: "Información geoespacial del número total de focos de calor por municipios en el departamento de Santa Cruz, registrados los tres días con mayor cantidad durante el mes de agosto, estos días fueron: sábado 17 (con 8.461 focos de calor), domingo 18 (con 7.506) y sábado 24 (con 5.715), incrementando m…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/metadata.json"
    title: "Metadatos de geonode:municipio_altofococalor_agosto2019_ad5b1c81 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mayor Cantidad de Focos de Calor registrados por Municipios mes de Agosto Departamento de Santa Cruz, Bolivia (2019)"
    alt_label:
      - "geonode:municipio_altofococalor_agosto2019_ad5b1c81"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 840802
      sha256: "1e41935df64cd4215190c669d4364e1bd5d68f3ef794b2037a2cbda2d24fba6a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2377057
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 154891
      sha256: "3a7ad6036883c201bb026a42b9272e47a8df97897f6e84a2e7680c222bbbc242"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.729661, -20.442616, -57.636517, -13.475739]
---

# Mayor Cantidad de Focos de Calor registrados por Municipios mes de Agosto Departamento de Santa Cruz, Bolivia (2019)

Información geoespacial del número total de focos de calor por municipios en el departamento de Santa Cruz, registrados los tres días con mayor cantidad durante el mes de agosto, estos días fueron: sábado 17 (con 8.461 focos de calor), domingo 18 (con 7.506) y sábado 24 (con 5.715), incrementando más los incendios forestales en la región. En cuatro municipios se presentaron más cantidad focos de calor: San Matías (3.884), San Rafael (3.446), San Ignacio (3.363) y Charagua (3.160) durante estos 3 días, esta información proviene del Ministerio de Medio Ambiente y Agua. Dato obtenido del Comando de Incidentes del Ministerio de Defensa al 2 de septiembre del presente año. Los límites municipales solo tienen carácter referencial.

## Ficha técnica

- **Capa original:** `geonode:municipio_altofococalor_agosto2019_ad5b1c81`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.729661, -20.442616, -57.636517, -13.475739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_altofococalor_agosto2019_ad5b1c81`).
[^metadata]: Metadatos de geonode:municipio_altofococalor_agosto2019_ad5b1c81 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_altofococalor_agosto2019_ad5b1c81/datapackage.json`).
