---
type: "Dataset"
title: "Mapa de ríos caudalosos del departamento de Tarija_ 2006"
description: "El presente mapa describe los ríos caudalosos del departamento de Tarija, dando a conocer la ubicación visual de estos ríos como el Río Pilcomayo, Tarija, Bermejo y río Camacho. Elaborado por el Gobierno Autónomo del departamento de Tarija, en el año 2006, a escala 1:500000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/metadata.json"
    title: "Metadatos de geonode:hidrografiaarea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de ríos caudalosos del departamento de Tarija_ 2006"
    alt_label:
      - "geonode:hidrografiaarea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 507149
      sha256: "1cadb3145e32e3340ebc0c65a4d0477d425e69ef522719e407f2f853c5215033"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1331145
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102233
      sha256: "2d221a1db6c81bfa40d72a918f9e5a91be22495220a14eb735db9c955ee2fddc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.421218, -22.922753, -62.620079, -20.906363]
---

# Mapa de ríos caudalosos del departamento de Tarija_ 2006

El presente mapa describe los ríos caudalosos del departamento de Tarija, dando a conocer la ubicación visual de estos ríos como el Río Pilcomayo, Tarija, Bermejo y río Camacho. Elaborado por el Gobierno Autónomo del departamento de Tarija, en el año 2006, a escala 1:500000.

## Ficha técnica

- **Capa original:** `geonode:hidrografiaarea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1879
- **Extensión WGS84:** `[-65.421218, -22.922753, -62.620079, -20.906363]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrografiaarea`).
[^metadata]: Metadatos de geonode:hidrografiaarea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrografiaarea/datapackage.json`).
