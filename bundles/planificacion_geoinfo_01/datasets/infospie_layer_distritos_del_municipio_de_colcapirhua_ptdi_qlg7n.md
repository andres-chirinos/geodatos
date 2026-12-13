---
type: "Dataset"
title: "Distritos del municipio de Colcapirhua- PTDI"
description: "El mapa presenta la división territorial en distritos del Municipio de Colcapirhua, según el PTDI 2021 - 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/metadata.json"
    title: "Metadatos de infospie:layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos del municipio de Colcapirhua- PTDI"
    alt_label:
      - "infospie:layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9410
      sha256: "3373a743b21d9ba5cf805697fd70329a5265d9dde823a71308fb207a895bc498"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21259
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23391
      sha256: "2a146cb81b0889ec7fcaa6ec71ab00765d6b732582e985fdf8c77ac42724f39a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.255253, -17.429189, -66.207289, -17.349891]
---

# Distritos del municipio de Colcapirhua- PTDI

El mapa presenta la división territorial en distritos del Municipio de Colcapirhua, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-66.255253, -17.429189, -66.207289, -17.349891]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_del_municipio_de_colcapi_96b980ee9833`).
[^metadata]: Metadatos de infospie:layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_del_municipio_de_colcapirhua_ptdi_qlg7n/datapackage.json`).
