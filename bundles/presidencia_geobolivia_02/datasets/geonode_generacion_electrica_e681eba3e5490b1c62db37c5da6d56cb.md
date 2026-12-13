---
type: "Dataset"
title: "Mapa de generación eléctrica en Bolivia, 2012"
description: "Este mapa representa la distribución espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la A…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/metadata.json"
    title: "Metadatos de geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de generación eléctrica en Bolivia, 2012"
    alt_label:
      - "geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb"
      - "geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7261
      sha256: "e92dd1d206807364b7cf50d1ecbd05466955e475e183e83a449f7db13121c0d8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25900
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23599
      sha256: "7d83931206d6169949cc9e6b8c03350d6f6ea901a426f773fae96e52b3ee0d2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -22.735455, -58.043194, -10.540529]
---

# Mapa de generación eléctrica en Bolivia, 2012

Este mapa representa la distribución espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a diciembre de 2012 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-68.762551, -22.735455, -58.043194, -10.540529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb`).
[^metadata]: Metadatos de geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d56cb/datapackage.json`).
