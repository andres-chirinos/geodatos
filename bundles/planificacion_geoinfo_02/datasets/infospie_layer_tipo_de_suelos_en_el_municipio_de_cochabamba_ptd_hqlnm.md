---
type: "Dataset"
title: "Tipo de suelos en el municipio de Cochabamba - PTDI"
description: "El mapa muestra el tipo de suelos presente en el Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/metadata.json"
    title: "Metadatos de infospie:layer_tipo_de_suelos_en_el_municipio_de_cochabamba__ptd_hqlnm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tipo de suelos en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_tipo_de_suelos_en_el_municipio_de_cochabamba__ptd_hqlnm"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28854
      sha256: "5becbe06a3e1e3b7f296c966a8c60f8bd4a191249461cfb57972d22c50b62d9e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 82402
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60219
      sha256: "a42b62d0b31d0d2eca9f12a6987e668974a47fc156e405e549e13b599a3e96b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280703, -17.53119, -66.06952, -17.257306]
---

# Tipo de suelos en el municipio de Cochabamba - PTDI

El mapa muestra el tipo de suelos presente en el Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_tipo_de_suelos_en_el_municipio_de_cochabamba__ptd_hqlnm`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.280703, -17.53119, -66.06952, -17.257306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tipo_de_suelos_en_el_municipio_de_01759c44d2cb`).
[^metadata]: Metadatos de infospie:layer_tipo_de_suelos_en_el_municipio_de_cochabamba__ptd_hqlnm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tipo_de_suelos_en_el_municipio_de_cochabamba_ptd_hqlnm/datapackage.json`).
