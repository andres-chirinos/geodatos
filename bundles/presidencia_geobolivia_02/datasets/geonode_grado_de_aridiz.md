---
type: "Dataset"
title: "grado_de_aridiz"
description: "Capa vectorial geonode:grado_de_aridiz de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/metadata.json"
    title: "Metadatos de geonode:grado_de_aridiz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "grado_de_aridiz"
    alt_label:
      - "geonode:grado_de_aridiz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 534692
      sha256: "dea4c5b5279deef90e507e282e3c1f9472d5e2cc0c869b4f0db3a5136c622ecc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1046054
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135337
      sha256: "53a5584fd8966409a99dc649c1ef872925e4f76b0015699ccb946336cb022c0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.917969, -57.428363, -9.656503]
---

# grado_de_aridiz

Capa vectorial geonode:grado_de_aridiz de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:grado_de_aridiz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.651537, -22.917969, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grado_de_aridiz`).
[^metadata]: Metadatos de geonode:grado_de_aridiz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grado_de_aridiz/datapackage.json`).
