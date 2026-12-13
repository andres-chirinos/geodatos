---
type: "Dataset"
title: "Área Protegida del Parque Ecológico Incachaca - GAM Colomi"
description: "Información geográfica del Área Protegida del Parque Ecológico Incachaca, creada mediante la Ley Municipal Nº 037/2016 de fecha 16 de marzo de 2016 y modificada a través de la Ley Municipal Autonómica Nº 17/2022 de fecha 03 de agosto de 2022. Categorizada como Parque Ecológico, pertenece a la ecorr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/metadata.json"
    title: "Metadatos de geonode:mmaya_pe_inachaca_e9d251af en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida del Parque Ecológico Incachaca - GAM Colomi"
    alt_label:
      - "geonode:mmaya_pe_inachaca_e9d251af"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2424
      sha256: "be3c40647b321c2367e23036b8cdb05f239d72e92cc7533ccbc88fdfb2aa6b32"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 622
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17064
      sha256: "f5d4a25c950cdc05716829b628f7be0fd732fb7ac397141acac821a2a32c37ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.830944, -17.261505, -65.811466, -17.227037]
---

# Área Protegida del Parque Ecológico Incachaca - GAM Colomi

Información geográfica del Área Protegida del Parque Ecológico Incachaca, creada mediante la Ley Municipal Nº 037/2016 de fecha 16 de marzo de 2016 y modificada a través de la Ley Municipal Autonómica Nº 17/2022 de fecha 03 de agosto de 2022. Categorizada como Parque Ecológico, pertenece a la ecorregión puna semi húmeda yungas.

## Ficha técnica

- **Capa original:** `geonode:mmaya_pe_inachaca_e9d251af`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.830944, -17.261505, -65.811466, -17.227037]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_pe_inachaca_e9d251af`).
[^metadata]: Metadatos de geonode:mmaya_pe_inachaca_e9d251af en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_pe_inachaca_e9d251af/datapackage.json`).
