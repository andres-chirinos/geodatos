---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia_ 2020"
description: "Este mapa representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de Fiscalización de Electricidad y Tecn…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/metadata.json"
    title: "Metadatos de geonode:lineas_at_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia_ 2020"
    alt_label:
      - "geonode:lineas_at_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 313759
      sha256: "084c2f0ce0be8f879d58bd8de317156bf96c3c1fc8779fa8d8eb14ef1f04e026"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 704312
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97139
      sha256: "ca47ae035eac944ab7296e5030569e7348bbd86022b014f143bf287f0b89a30d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.64001, -14.339592]
---

# Red eléctrica de alta tensión en Bolivia_ 2020

Este mapa representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos actualizados a marzo del año 2020.

## Ficha técnica

- **Capa original:** `geonode:lineas_at_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 257
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.64001, -14.339592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2020`).
[^metadata]: Metadatos de geonode:lineas_at_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2020/datapackage.json`).
