---
type: "Dataset"
title: "Líneas de Transmisión SIN Bolivia 2022"
description: "Líneas de Transmisión y Subtransmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Renovables con datos del Comité Nacional de Despacho de Carga CNDC, para el 12 de diciembre de 2022. Contiene información de ubicación, longitud, emp…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/metadata.json"
    title: "Metadatos de infospie:layer_lineas_de_transmision_sin_bolivia_2022_jc3f2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transmisión SIN Bolivia 2022"
    alt_label:
      - "infospie:layer_lineas_de_transmision_sin_bolivia_2022_jc3f2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386516
      sha256: "5fe29f0d60eb5224a0fbbe69fe3c66e3bc2c0daecfce01e827565a0940926059"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 990971
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83714
      sha256: "154c5ce099d780643cc2ed133b59d27ae899fbdca3fa43daeb49e9e4c7f6d199"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.714312, -62.518619, -13.74719]
---

# Líneas de Transmisión SIN Bolivia 2022

Líneas de Transmisión y Subtransmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Renovables con datos del Comité Nacional de Despacho de Carga CNDC, para el 12 de diciembre de 2022. Contiene información de ubicación, longitud, empresa a cargo, Sistema Troncal Interconectado STI.

## Ficha técnica

- **Capa original:** `infospie:layer_lineas_de_transmision_sin_bolivia_2022_jc3f2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 288
- **Extensión WGS84:** `[-69.034084, -22.714312, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2`).
[^metadata]: Metadatos de infospie:layer_lineas_de_transmision_sin_bolivia_2022_jc3f2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_2022_jc3f2/datapackage.json`).
