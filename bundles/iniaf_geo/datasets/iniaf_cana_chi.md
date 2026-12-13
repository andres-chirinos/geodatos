---
type: "Dataset"
title: "cana_chi"
description: "Capa vectorial iniaf:cana_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_cana_chi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_cana_chi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/metadata.json"
    title: "Metadatos de iniaf:cana_chi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cana_chi"
    alt_label:
      - "iniaf:cana_chi"
      - "geodatosbolivia_iniaf_geo_iniaf_cana_chi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_cana_chi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 106990942
      sha256: "25882d656d1e57988dd94416b130db9e7ab694f6b6d77bf08f2d5acbe183deca"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_cana_chi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 333191055
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_cana_chi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9261571
      sha256: "12a4780ed7a13387760197f38ade10b1fb824a1092ba4d5630d6a68096828267"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.248708, -17.499137, -59.498026, -13.634271]
---

# cana_chi

Capa vectorial iniaf:cana_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:cana_chi`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_cana_chi`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_cana_chi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-65.248708, -17.499137, -59.498026, -13.634271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_cana_chi) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_cana_chi`).
[^metadata]: Metadatos de iniaf:cana_chi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_cana_chi/datapackage.json`).
