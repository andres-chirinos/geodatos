---
type: "Dataset"
title: "aphelandracastanifolia"
description: "Capa vectorial geonode:aphelandracastanifolia de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/metadata.json"
    title: "Metadatos de geonode:aphelandracastanifolia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aphelandracastanifolia"
    alt_label:
      - "geonode:aphelandracastanifolia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63683
      sha256: "965273654e279676bdce8038185847cf59bb85efa49f8b7a99dea237f04e110e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1729160
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90353
      sha256: "aff9d926b41ed7e60950b9ac4a6f6c83a2d6de55911dfe9b1b1ba3407523925f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.849994, -17.933331, -64.124994, -11.916664]
---

# aphelandracastanifolia

Capa vectorial geonode:aphelandracastanifolia de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:aphelandracastanifolia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1616
- **Extensión WGS84:** `[-72.849994, -17.933331, -64.124994, -11.916664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandracastanifolia`).
[^metadata]: Metadatos de geonode:aphelandracastanifolia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandracastanifolia/datapackage.json`).
