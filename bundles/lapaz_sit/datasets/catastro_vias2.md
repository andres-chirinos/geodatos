---
type: "Dataset"
title: "Catastro vias"
description: "Catastro vias fuera de linea"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_vias2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_vias2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/metadata.json"
    title: "Metadatos de catastro:vias2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro vias"
    alt_label:
      - "catastro:vias2"
      - "geodatosbolivia_lapaz_sit_catastro_vias2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_vias2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 484296
      sha256: "42a7e998e1e08da1da47e491085c03b35872e6bd3a4c6c11c5586fd281f7a8d2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_vias2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2390969
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_vias2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 241756
      sha256: "5e5ec2924272d5c0d93e650b7577a98e71081aee173ac63cdbe82f1bcb4287a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170681, -16.601502, -67.98538, -16.045082]
---

# Catastro vias

Catastro vias fuera de linea

## Ficha técnica

- **Capa original:** `catastro:vias2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_vias2`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_vias2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170681, -16.601502, -67.98538, -16.045082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_vias2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_vias2`).
[^metadata]: Metadatos de catastro:vias2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias2/datapackage.json`).
