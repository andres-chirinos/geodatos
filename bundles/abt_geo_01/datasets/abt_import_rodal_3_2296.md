---
type: "Dataset"
title: "import_rodal_3_2296"
description: "Capa vectorial abt:import_rodal_3_2296 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_3_2296"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_3_2296)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/metadata.json"
    title: "Metadatos de abt:import_rodal_3_2296 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal_3_2296"
    alt_label:
      - "abt:import_rodal_3_2296"
      - "geodatosbolivia_abt_geo_abt_import_rodal_3_2296"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_3_2296/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7152
      sha256: "dfd437145fcac2459d90fe9b27e7aa2adc2a5f9bd677ca1fa00824fe32b1d282"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_3_2296/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6094
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_3_2296/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18788
      sha256: "d6b894ade4bfb8dd41ac3e83971c6d3d5f3fe15adcd6d2b128f3d5efcb0abea7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.217022, -17.686263, -63.209827, -17.676643]
---

# import_rodal_3_2296

Capa vectorial abt:import_rodal_3_2296 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal_3_2296`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal_3_2296`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_3_2296)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.217022, -17.686263, -63.209827, -17.676643]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_3_2296) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_3_2296`).
[^metadata]: Metadatos de abt:import_rodal_3_2296 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_3_2296/datapackage.json`).
