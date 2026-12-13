---
type: "Dataset"
title: "Líneas de Transmisión SIN Bolivia (Alta tensión) 2024"
description: "Líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energias Renovables con datos del Comité Nacional de Despacho de Carga CNDC, para el 4 de abril de 2024. Contiene información de ubicación, longitud, empresa a…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/metadata.json"
    title: "Metadatos de infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transmisión SIN Bolivia (Alta tensión) 2024"
    alt_label:
      - "infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 385925
      sha256: "229663fd56ff45230683376e2e8307eff441b19943749891043e914dd87f738a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 994715
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83743
      sha256: "da03b2aa0adfee3c20e1362c6ac4a26d3b7a3264bb92fa8d9ab034958bc0e8ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.714312, -62.518619, -13.74719]
---

# Líneas de Transmisión SIN Bolivia (Alta tensión) 2024

Líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energias Renovables con datos del Comité Nacional de Despacho de Carga CNDC, para el 4 de abril de 2024. Contiene información de ubicación, longitud, empresa a cargo, Sistema Troncal Interconectado STI.

## Ficha técnica

- **Capa original:** `infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 288
- **Extensión WGS84:** `[-69.034084, -22.714312, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_de_transmision_sin_bolivia_b2dfcc130c00`).
[^metadata]: Metadatos de infospie:layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_de_transmision_sin_bolivia_alta_tension_20_zebj2/datapackage.json`).
