---
type: "Dataset"
title: "tomate_cha"
description: "Capa vectorial iniaf:tomate_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "iniaf_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_tomate_cha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_tomate_cha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/metadata.json"
    title: "Metadatos de iniaf:tomate_cha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tomate_cha"
    alt_label:
      - "iniaf:tomate_cha"
      - "geodatosbolivia_iniaf_geo_iniaf_tomate_cha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_tomate_cha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13454545
      sha256: "0cc04306fdcaa9e3f89f85ca6209fa0c5f8a0051d5957a87c6d9dc27f8e44383"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_tomate_cha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37031023
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_tomate_cha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4899027
      sha256: "c1e038131e529a76843f8c67e26d4ce54264424baf0e9e5547b752616c549c9f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/iniaf_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.703262, -21.975046, -63.171338, -17.674823]
---

# tomate_cha

Capa vectorial iniaf:tomate_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:tomate_cha`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_tomate_cha`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_tomate_cha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-64.703262, -21.975046, -63.171338, -17.674823]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_tomate_cha) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_tomate_cha`).
[^metadata]: Metadatos de iniaf:tomate_cha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_tomate_cha/datapackage.json`).
