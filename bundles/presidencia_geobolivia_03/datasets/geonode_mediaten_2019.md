---
type: "Dataset"
title: "Líneas de Media Tensión 2019_ Bolivia"
description: "El mapa muestra las líneas de Media Tensión del Sistema Interconectado Nacional (SIN) y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA), mediante la solicitud a las Empresas Distribuidoras y Cooperativas, para el año 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/metadata.json"
    title: "Metadatos de geonode:mediaten_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Media Tensión 2019_ Bolivia"
    alt_label:
      - "geonode:mediaten_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16977345
      sha256: "36e0ce637547f3f2a86b632f38b15b97ee4b5a672d2820e23c1f1028ce265c2b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39202252
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3297276
      sha256: "32e2c4399435eb7fe8b389492bf21155e91473ec9818cfb9816a238cd3e8c21b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -22.864116, -57.700456, -10.522061]
---

# Líneas de Media Tensión 2019_ Bolivia

El mapa muestra las líneas de Media Tensión del Sistema Interconectado Nacional (SIN) y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA), mediante la solicitud a las Empresas Distribuidoras y Cooperativas, para el año 2019.

## Ficha técnica

- **Capa original:** `geonode:mediaten_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 515
- **Extensión WGS84:** `[-69.593128, -22.864116, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mediaten_2019`).
[^metadata]: Metadatos de geonode:mediaten_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mediaten_2019/datapackage.json`).
