---
type: "Dataset"
title: "Analisis Manzanas catastro"
description: "Capa vectorial catastro:acat_manzanas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/metadata.json"
    title: "Metadatos de catastro:acat_manzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Analisis Manzanas catastro"
    alt_label:
      - "catastro:acat_manzanas"
      - "geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15957884
      sha256: "c081b2adf8a1b4e876effffb843f84f753548377fb4f0fb3aeaa2651baf1225d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54895621
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2081761
      sha256: "110a1cca0538d08dc270b3f1705e567d6406507265aa844263c8eb6a56c869e7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.608152, -67.656207, -15.667501]
---

# Analisis Manzanas catastro

Capa vectorial catastro:acat_manzanas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:acat_manzanas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 14154
- **Extensión WGS84:** `[-68.170934, -16.608152, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_acat_manzanas`).
[^metadata]: Metadatos de catastro:acat_manzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_manzanas/datapackage.json`).
