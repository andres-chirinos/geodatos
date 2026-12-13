---
type: "Dataset"
title: "Distritos en el municipio de Cochabamba - PTDI"
description: "El mapa presenta la división territorial en distritos del Municipio de Cochabamba, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/metadata.json"
    title: "Metadatos de infospie:layer_distritos_en_el_municipio_de_cochabamba__ptdi_s4gwo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_distritos_en_el_municipio_de_cochabamba__ptdi_s4gwo"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52835
      sha256: "7eca69d4a56fbfc192086d4aa701dfe6484d493e2767057a94633b74c363f69c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 193238
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59000
      sha256: "08b853f3ce3c941796103fb2225b71efef6d92af95a83354616a1467340d66fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280703, -17.53119, -66.06952, -17.257306]
---

# Distritos en el municipio de Cochabamba - PTDI

El mapa presenta la división territorial en distritos del Municipio de Cochabamba, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_distritos_en_el_municipio_de_cochabamba__ptdi_s4gwo`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-66.280703, -17.53119, -66.06952, -17.257306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_en_el_municipio_de_cocha_cb40f736fbd1`).
[^metadata]: Metadatos de infospie:layer_distritos_en_el_municipio_de_cochabamba__ptdi_s4gwo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_en_el_municipio_de_cochabamba_ptdi_s4gwo/datapackage.json`).
