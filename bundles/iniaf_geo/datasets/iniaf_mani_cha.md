---
type: "Dataset"
title: "mani_cha"
description: "Capa vectorial iniaf:mani_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_mani_cha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_mani_cha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/metadata.json"
    title: "Metadatos de iniaf:mani_cha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mani_cha"
    alt_label:
      - "iniaf:mani_cha"
      - "geodatosbolivia_iniaf_geo_iniaf_mani_cha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_mani_cha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26860464
      sha256: "4c145c644590ac05af70a854861e17f053e1789b4014a80ecebf73dd949c68a9"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_mani_cha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 74426683
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_mani_cha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9445197
      sha256: "6b45d6685604911097ca47431d584f5db9d9617ded351c63dc4acdba795dc8a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.22075, -22.021566, -62.90562, -19.025001]
---

# mani_cha

Capa vectorial iniaf:mani_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:mani_cha`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_mani_cha`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_mani_cha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.22075, -22.021566, -62.90562, -19.025001]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_mani_cha) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_mani_cha`).
[^metadata]: Metadatos de iniaf:mani_cha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_mani_cha/datapackage.json`).
