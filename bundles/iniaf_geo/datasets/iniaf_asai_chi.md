---
type: "Dataset"
title: "asai_chi"
description: "Capa vectorial iniaf:asai_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_asai_chi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_asai_chi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/metadata.json"
    title: "Metadatos de iniaf:asai_chi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "asai_chi"
    alt_label:
      - "iniaf:asai_chi"
      - "geodatosbolivia_iniaf_geo_iniaf_asai_chi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_asai_chi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1012830
      sha256: "f0c8638eb81e701e05a914d0a3a5b669006989e6bcb69a30002f587fa96235b0"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_asai_chi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8414092
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_asai_chi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 564365
      sha256: "6acd3a570c0dbf6c266c4fccd0d73f4ee2d3c490d44103ac6b1c8b422b4d8765"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.052016, -15.09756, -60.413455, -13.668389]
---

# asai_chi

Capa vectorial iniaf:asai_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:asai_chi`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_asai_chi`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_asai_chi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-62.052016, -15.09756, -60.413455, -13.668389]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_asai_chi) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_asai_chi`).
[^metadata]: Metadatos de iniaf:asai_chi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_asai_chi/datapackage.json`).
