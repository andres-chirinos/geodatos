---
type: "Dataset"
title: "Mapa de ecorregiones de Bolivia - WWF 2001"
description: "Este mapa presenta el conjunto de ecorregiones de Bolivia definidas por la WWF como áreas extensas de tierra o agua que contienen un conjunto geográficamente distintivo de comunidades naturales que comparten la gran mayoría de sus especies y dinámicas ecológicas, comparten condiciones medioambienta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/metadata.json"
    title: "Metadatos de geonode:ecoregiones_wwf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de ecorregiones de Bolivia - WWF 2001"
    alt_label:
      - "geonode:ecoregiones_wwf"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1157308
      sha256: "ecfe3a17dac497d81ca17fa50913554e063aa201d0b45ccf44b8a1f458254af8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2666328
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 277189
      sha256: "2c00bf93b13c58770ddb68861594b79ba679f82c8d9183a4632a6320110a31cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643287, -22.90294, -57.452974, -9.665809]
---

# Mapa de ecorregiones de Bolivia - WWF 2001

Este mapa presenta el conjunto de ecorregiones de Bolivia definidas por la WWF como áreas extensas de tierra o agua que contienen un conjunto geográficamente distintivo de comunidades naturales que comparten la gran mayoría de sus especies y dinámicas ecológicas, comparten condiciones medioambientales similares e interactúan ecológicamante de manera determinante para su subsistencia a largo plazo. Elaborado por la World Wide Fund for Nature (WWF) en el año 2001.

## Ficha técnica

- **Capa original:** `geonode:ecoregiones_wwf`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.643287, -22.90294, -57.452974, -9.665809]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_wwf`).
[^metadata]: Metadatos de geonode:ecoregiones_wwf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_wwf/datapackage.json`).
