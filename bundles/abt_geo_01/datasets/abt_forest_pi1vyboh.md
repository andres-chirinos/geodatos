---
type: "Dataset"
title: "forest_pi1vyboh"
description: "Capa vectorial abt:forest_pi1vyboh de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_pi1vyboh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_pi1vyboh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/metadata.json"
    title: "Metadatos de abt:forest_pi1vyboh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "forest_pi1vyboh"
    alt_label:
      - "abt:forest_pi1vyboh"
      - "geodatosbolivia_abt_geo_abt_forest_pi1vyboh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_pi1vyboh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9083
      sha256: "835b324c384e64065abc20fdc812e239ab9aed1be781fb29100fcd8a6e5d26c6"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_pi1vyboh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3904
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_pi1vyboh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17292
      sha256: "dcce46a234783208305e90c1250ecb1b387ee43ce92ef226d88e1491f058871b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.218233, -17.686263, -63.20828, -17.67664]
---

# forest_pi1vyboh

Capa vectorial abt:forest_pi1vyboh de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:forest_pi1vyboh`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_forest_pi1vyboh`](https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_pi1vyboh)[^archive]
- **Fecha de archivado:** `2026-08-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.218233, -17.686263, -63.20828, -17.67664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_pi1vyboh) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_pi1vyboh`).
[^metadata]: Metadatos de abt:forest_pi1vyboh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_pi1vyboh/datapackage.json`).
