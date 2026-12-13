---
type: "Dataset"
title: "Cuenca Hidrografica"
description: "Cuencas hidrográficas Municipio de La Paz, SMGVA"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/metadata.json"
    title: "Metadatos de lapaz:cuencahidrografica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca Hidrografica"
    alt_label:
      - "lapaz:cuencahidrografica"
      - "geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 56321
      sha256: "530b96e901917fcd6c36b2b9f1fce5eaf1908f9bd087fe35625a7fa76b7ebc3a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 199623
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54887
      sha256: "0207bfc2f61d2bc3f8939b4d75afa16eabc66910d6b3d33a32535f7f74d70c98"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.185329, -16.621556, -67.935628, -16.301288]
---

# Cuenca Hidrografica

Cuencas hidrográficas Municipio de La Paz, SMGVA

## Ficha técnica

- **Capa original:** `lapaz:cuencahidrografica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.185329, -16.621556, -67.935628, -16.301288]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_cuencahidrografica`).
[^metadata]: Metadatos de lapaz:cuencahidrografica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_cuencahidrografica/datapackage.json`).
