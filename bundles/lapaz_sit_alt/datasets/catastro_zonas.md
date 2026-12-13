---
type: "Dataset"
title: "Zonas Barrios"
description: "Estructura de Barios, Consejo Municipal"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_zonas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_zonas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/metadata.json"
    title: "Metadatos de catastro:zonas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Barrios"
    alt_label:
      - "catastro:zonas"
      - "geodatosbolivia_lapaz_sit_alt_catastro_zonas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_zonas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58483
      sha256: "0d42f1685bcf280be53243b83542a59e961d71328982bf6a9efcfecd9cd95d85"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_zonas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 212598
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_zonas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75279
      sha256: "f54a635ce45f5a116e0575a9800a0df1ec2c4825de8bc797c526b38a93664fb6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171583, -16.608981, -68.019378, -16.433192]
---

# Zonas Barrios

Estructura de Barios, Consejo Municipal

## Ficha técnica

- **Capa original:** `catastro:zonas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_zonas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_zonas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-68.171583, -16.608981, -68.019378, -16.433192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_zonas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_zonas`).
[^metadata]: Metadatos de catastro:zonas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonas/datapackage.json`).
