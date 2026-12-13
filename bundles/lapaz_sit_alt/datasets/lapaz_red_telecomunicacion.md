---
type: "Dataset"
title: "Red de Telecomunicaciones"
description: "Redes de telecomunicaciones que operan en el Municipio de La Paz, fuente SIREMU."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_telecomunicacion/metadata.json"
    title: "Metadatos de lapaz:red_telecomunicacion en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Telecomunicaciones"
    alt_label:
      - "lapaz:red_telecomunicacion"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3961295
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26612014
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.171856, -16.602593, -68.014993, -16.43665]
---

# Red de Telecomunicaciones

Redes de telecomunicaciones que operan en el Municipio de La Paz, fuente SIREMU.

## Ficha técnica

- **Capa original:** `lapaz:red_telecomunicacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 87196
- **Extensión WGS84:** `[-68.171856, -16.602593, -68.014993, -16.43665]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_telecomunicacion`).
[^metadata]: Metadatos de lapaz:red_telecomunicacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_telecomunicacion/metadata.json`).
