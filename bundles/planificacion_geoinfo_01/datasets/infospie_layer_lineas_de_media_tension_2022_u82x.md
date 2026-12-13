---
type: "Dataset"
title: "Líneas de Media Tensión 2022"
description: "Líneas de Media Tensión del Sistema Interconectado Nacional SIN y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Renovables, mediante la Solicitud a las Empresas Distribuidoras y Cooperativas, a diciembre del año 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/metadata.json"
    title: "Metadatos de infospie:layer_lineas_de_media_tension_2022_u82x en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Media Tensión 2022"
    alt_label:
      - "infospie:layer_lineas_de_media_tension_2022_u82x"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16362285
      sha256: "460498238b2c577e2c9a75690cfc26532735de7ce1979850cd52c4aeedffa37c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42989957
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3772980
      sha256: "cfa9ad8523f111041425ae6ec6410422a423c8f673b2f6129bc3453e0bc5ec4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.606243, -22.865041, -57.700456, -10.522061]
---

# Líneas de Media Tensión 2022

Líneas de Media Tensión del Sistema Interconectado Nacional SIN y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Renovables, mediante la Solicitud a las Empresas Distribuidoras y Cooperativas, a diciembre del año 2022.

## Ficha técnica

- **Capa original:** `infospie:layer_lineas_de_media_tension_2022_u82x`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 242
- **Extensión WGS84:** `[-69.606243, -22.865041, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_media_tension_2022_u82x`).
[^metadata]: Metadatos de infospie:layer_lineas_de_media_tension_2022_u82x en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_media_tension_2022_u82x/datapackage.json`).
