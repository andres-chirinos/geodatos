---
type: "Dataset"
title: "lapazlimpia_zona"
description: "Capa vectorial catastro:lapazlimpia_zona de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/metadata.json"
    title: "Metadatos de catastro:lapazlimpia_zona en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lapazlimpia_zona"
    alt_label:
      - "catastro:lapazlimpia_zona"
      - "geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18088
      sha256: "ef46cc704869ec3773ed2c7fbfac0409ed4d372106599100536f8030c2c03ebe"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51622
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31264
      sha256: "f5ecbbfb5b643061c385a29b21dc117b0e38198affdc7a32f7962b1949f83a6b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181206, -16.60924, -68.080663, -16.443604]
---

# lapazlimpia_zona

Capa vectorial catastro:lapazlimpia_zona de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:lapazlimpia_zona`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.181206, -16.60924, -68.080663, -16.443604]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lapazlimpia_zona`).
[^metadata]: Metadatos de catastro:lapazlimpia_zona en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lapazlimpia_zona/datapackage.json`).
