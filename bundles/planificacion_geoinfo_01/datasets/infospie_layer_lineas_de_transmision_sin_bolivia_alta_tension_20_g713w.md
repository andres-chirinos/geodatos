---
type: "Dataset"
title: "Líneas de Transmisión SIN Bolivia (Alta tensión) 2023"
description: "Líneas de Transmisión y Subtransmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energias Renovables con datos del Comité Nacional de Despacho de Carga CNDC, para el 10 de agosto de 2023. Contiene información de ubicación, longitud, empres…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/metadata.json"
    title: "Metadatos de infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transmisión SIN Bolivia (Alta tensión) 2023"
    alt_label:
      - "infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 377979
      sha256: "22a667f3f4e6c07eabd1b933dec7dd68995cbd20156e3356808f85fe2888498e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 978504
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108911
      sha256: "d95c4fae64dd72a8ce2564d512aed84f0e81a183a98c2b872e48cf210fe0f012"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.714312, -62.518619, -14.340621]
---

# Líneas de Transmisión SIN Bolivia (Alta tensión) 2023

Líneas de Transmisión y Subtransmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energias Renovables con datos del Comité Nacional de Despacho de Carga CNDC, para el 10 de agosto de 2023. Contiene información de ubicación, longitud, empresa a cargo, Sistema Troncal Interconectado STI.

## Ficha técnica

- **Capa original:** `infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 286
- **Extensión WGS84:** `[-69.034084, -22.714312, -62.518619, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_548769bafbe7`).
[^metadata]: Metadatos de infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_g713w/datapackage.json`).
