---
type: "Dataset"
title: "delapaz_zonas_cobertura"
description: "Capa vectorial catastro:delapaz_zonas_cobertura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/metadata.json"
    title: "Metadatos de catastro:delapaz_zonas_cobertura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "delapaz_zonas_cobertura"
    alt_label:
      - "catastro:delapaz_zonas_cobertura"
      - "geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89691
      sha256: "62f30ea58eb144d0c3ecac71fc352213fe0a2f031281fd53f4cf8d0ffb1204f7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 485905
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104040
      sha256: "da6c2b88ee982d7fb0971bbc76d11e216132e8d3a735e780fdd9ccfb95877aaf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17106, -16.58032, -68.014869, -16.327953]
---

# delapaz_zonas_cobertura

Capa vectorial catastro:delapaz_zonas_cobertura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:delapaz_zonas_cobertura`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 423
- **Extensión WGS84:** `[-68.17106, -16.58032, -68.014869, -16.327953]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_delapaz_zonas_cobertura`).
[^metadata]: Metadatos de catastro:delapaz_zonas_cobertura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_delapaz_zonas_cobertura/datapackage.json`).
