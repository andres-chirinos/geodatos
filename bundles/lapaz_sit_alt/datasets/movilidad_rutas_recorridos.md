---
type: "Dataset"
title: "Rutas y recorridos 2019"
description: "Rutas y recorridos 2019"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/metadata.json"
    title: "Metadatos de movilidad:rutas_recorridos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas y recorridos 2019"
    alt_label:
      - "movilidad:rutas_recorridos"
      - "geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1219051
      sha256: "e509423a9962f5373a2b06f418deb1cc778047b0963e1c45e90fecbeb6f2709f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10603155
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 777597
      sha256: "9392eb1c6c28d80a453de03aba17d3ba39bdb9514952846a8414ea8288507701"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170962, -16.606912, -68.024254, -16.429794]
---

# Rutas y recorridos 2019

Rutas y recorridos 2019

## Ficha técnica

- **Capa original:** `movilidad:rutas_recorridos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 921
- **Extensión WGS84:** `[-68.170962, -16.606912, -68.024254, -16.429794]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_rutas_recorridos`).
[^metadata]: Metadatos de movilidad:rutas_recorridos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_rutas_recorridos/datapackage.json`).
