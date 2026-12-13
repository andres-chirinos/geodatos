---
type: "Dataset"
title: "catastromanzanas_zona_fl"
description: "Capa vectorial catastro:manzanas_zona de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas_zona"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_manzanas_zona)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/metadata.json"
    title: "Metadatos de catastro:manzanas_zona en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "catastromanzanas_zona_fl"
    alt_label:
      - "catastro:manzanas_zona"
      - "geodatosbolivia_lapaz_sit_catastro_manzanas_zona"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas_zona/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5935475
      sha256: "bb38c7d9b1c436f37d341af370f76795df8c6d6244df981d5d608e8b22f4376a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas_zona/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19947160
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas_zona/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 630197
      sha256: "599997016ebf8144fa21d6ef1c67630ff3430cd1c89cbe17cb4df69c28220f10"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.599831, -67.656207, -15.667501]
---

# catastromanzanas_zona_fl

Capa vectorial catastro:manzanas_zona de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:manzanas_zona`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_manzanas_zona`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas_zona)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170934, -16.599831, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_manzanas_zona) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas_zona`).
[^metadata]: Metadatos de catastro:manzanas_zona en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas_zona/datapackage.json`).
