---
type: "Dataset"
title: "Zona Tradicional de Hidrocarburos"
description: "El mapa muestra la zona tradicional de hidrocarburos donde se han encontrado y explotado reservas de petróleo y gas de manera convencional durante muchos años. Estas zonas suelen tener características geológicas bien conocidas y establecidas, lo que facilita la exploración y extracción de hidrocarb…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/metadata.json"
    title: "Metadatos de infospie:layer_zona_tradicional_de_hidrocarburos_m0nzc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zona Tradicional de Hidrocarburos"
    alt_label:
      - "infospie:layer_zona_tradicional_de_hidrocarburos_m0nzc"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6318
      sha256: "b2a54856dc9db5a0e45d99271685b0fc2a6495fb470cca976d1cd87cfb95b3c7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7189
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20905
      sha256: "396e411fa2f3d72b2b1a259b34676bc500349291d0907569bd7159d22a442264"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.998882, -22.740503, -62.006592, -16.824085]
---

# Zona Tradicional de Hidrocarburos

El mapa muestra la zona tradicional de hidrocarburos donde se han encontrado y explotado reservas de petróleo y gas de manera convencional durante muchos años. Estas zonas suelen tener características geológicas bien conocidas y establecidas, lo que facilita la exploración y extracción de hidrocarburos.

## Ficha técnica

- **Capa original:** `infospie:layer_zona_tradicional_de_hidrocarburos_m0nzc`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.998882, -22.740503, -62.006592, -16.824085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc`).
[^metadata]: Metadatos de infospie:layer_zona_tradicional_de_hidrocarburos_m0nzc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zona_tradicional_de_hidrocarburos_m0nzc/datapackage.json`).
