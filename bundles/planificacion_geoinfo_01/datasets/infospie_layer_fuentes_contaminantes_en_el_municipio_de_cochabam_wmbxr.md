---
type: "Dataset"
title: "Fuentes Contaminantes en el municipio de Cochabamba - PTDI"
description: "En el mapa se identifican las principales fuentes de contaminación ambiental en el Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/metadata.json"
    title: "Metadatos de infospie:layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fuentes Contaminantes en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22329
      sha256: "cdd8b7a6348337d0319b8228f9251927c0dd8b843547eed64f6b90087b51f12d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 134203
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30629
      sha256: "67908fed664f84d155ce2bfed4700e3b8f080039766041639293b1f5ef2cc37f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.343437, -17.517961, -66.036129, -17.318164]
---

# Fuentes Contaminantes en el municipio de Cochabamba - PTDI

En el mapa se identifican las principales fuentes de contaminación ambiental en el Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 422
- **Extensión WGS84:** `[-66.343437, -17.517961, -66.036129, -17.318164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_fuentes_contaminantes_en_el_munici_7accc9d8553d`).
[^metadata]: Metadatos de infospie:layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fuentes_contaminantes_en_el_municipio_de_cochabam_wmbxr/datapackage.json`).
