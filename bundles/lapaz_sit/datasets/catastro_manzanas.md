---
type: "Dataset"
title: "Catastro manzanas"
description: "Catastro Manzanas fuera de linea"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_manzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/metadata.json"
    title: "Metadatos de catastro:manzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro manzanas"
    alt_label:
      - "catastro:manzanas"
      - "geodatosbolivia_lapaz_sit_catastro_manzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6587626
      sha256: "f1a8b10df45e8bfb3523696f24dc360a786b7294e94a4df6375591cfcef5b66d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21364305
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 744217
      sha256: "ad40537c737f6b93d830ea1f99b51f2c1e08caf54da8f9213f459cd741e97c2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170811, -16.603259, -67.726345, -15.861864]
---

# Catastro manzanas

Catastro Manzanas fuera de linea

## Ficha técnica

- **Capa original:** `catastro:manzanas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_manzanas`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170811, -16.603259, -67.726345, -15.861864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_manzanas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas`).
[^metadata]: Metadatos de catastro:manzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas/datapackage.json`).
