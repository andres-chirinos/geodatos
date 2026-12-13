---
type: "Dataset"
title: "import_polig_plt_6159"
description: "Capa vectorial abt:import_polig_plt_6159 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plt_6159"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plt_6159)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/metadata.json"
    title: "Metadatos de abt:import_polig_plt_6159 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_polig_plt_6159"
    alt_label:
      - "abt:import_polig_plt_6159"
      - "geodatosbolivia_abt_geo_abt_import_polig_plt_6159"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plt_6159/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6386
      sha256: "4a414b0a998864a075f2c3708aa81a9a8af59dbf5ad2d47c3fb6604646796319"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plt_6159/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1941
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.944355, -17.749371, -64.943075, -17.748304]
---

# import_polig_plt_6159

Capa vectorial abt:import_polig_plt_6159 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_polig_plt_6159`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_polig_plt_6159`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plt_6159)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.944355, -17.749371, -64.943075, -17.748304]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plt_6159) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plt_6159`).
[^metadata]: Metadatos de abt:import_polig_plt_6159 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plt_6159/datapackage.json`).
