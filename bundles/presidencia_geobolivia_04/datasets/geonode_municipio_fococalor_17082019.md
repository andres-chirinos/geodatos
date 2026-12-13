---
type: "Dataset"
title: "Focos de Calor por Municipio en el departamento de Santa Cruz el 17 agosto 2019_ Bolivia"
description: "El mapa muestra el número de focos de calor por municipio en el departamento Santa Cruz presentados el 17 de agosto, en esta fecha se tiene la primera mayor cantidad alcanzando 8.461 focos de calor registrados durante este mes, lo que incremento más los incendios forestales, esta información fue pr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/metadata.json"
    title: "Metadatos de geonode:municipio_fococalor_17082019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos de Calor por Municipio en el departamento de Santa Cruz el 17 agosto 2019_ Bolivia"
    alt_label:
      - "geonode:municipio_fococalor_17082019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1076895
      sha256: "1031afc5f90bb65f2a0021330cb2ddafcb9370fc02c71e4055e1188f3afe72a8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2376143
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 148263
      sha256: "664438c1f48b4c0ba474df3a38b2d63a9bc3a795e1f33da7bdc1e3d397ada56c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.729661, -20.442616, -57.636517, -13.475739]
---

# Focos de Calor por Municipio en el departamento de Santa Cruz el 17 agosto 2019_ Bolivia

El mapa muestra el número de focos de calor por municipio en el departamento Santa Cruz presentados el 17 de agosto, en esta fecha se tiene la primera mayor cantidad alcanzando 8.461 focos de calor registrados durante este mes, lo que incremento más los incendios forestales, esta información fue procesada por el Ministerio de Medio Ambiente y Agua. Los municipios con mayor focos de calor son: San Ignacio (1.588 focos de calor), San Rafael (1.523), San Matías (1.273) y Charagua (1.092). Dato obtenido del Comando de Incidentes del Ministerio de Defensa el 2 de septiembre del presente año, los límites municipales solo tiene carácter referencial.

## Ficha técnica

- **Capa original:** `geonode:municipio_fococalor_17082019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.729661, -20.442616, -57.636517, -13.475739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor_17082019`).
[^metadata]: Metadatos de geonode:municipio_fococalor_17082019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor_17082019/datapackage.json`).
