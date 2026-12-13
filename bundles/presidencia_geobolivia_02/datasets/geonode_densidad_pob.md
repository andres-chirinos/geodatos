---
type: "Dataset"
title: "densidad_pob"
description: "Capa vectorial geonode:densidad_pob de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/metadata.json"
    title: "Metadatos de geonode:densidad_pob en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "densidad_pob"
    alt_label:
      - "geonode:densidad_pob"
      - "geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 107734
      sha256: "fdfe5299c2103dce86e4a2cc6219c0f90206a9919cb3cbee15713118fc1d4164"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290506
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104238
      sha256: "6a2eafff8ae6ea5bc2074ce012229ae1674d4352311a6bcfa6e7968c6da6a66c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.693227, -21.511627, -62.196032, -18.343916]
---

# densidad_pob

Capa vectorial geonode:densidad_pob de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:densidad_pob`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-65.693227, -21.511627, -62.196032, -18.343916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_pob`).
[^metadata]: Metadatos de geonode:densidad_pob en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_pob/datapackage.json`).
