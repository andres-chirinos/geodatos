---
type: "Dataset"
title: "predio_00ba4845"
description: "Capa vectorial abt:predio_00ba4845 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_00ba4845"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_00ba4845)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/metadata.json"
    title: "Metadatos de abt:predio_00ba4845 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_00ba4845"
    alt_label:
      - "abt:predio_00ba4845"
      - "geodatosbolivia_abt_geo_abt_predio_00ba4845"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_00ba4845/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6030
      sha256: "593ceea6a4f13fd065d257cb80b9da5ee00ab10b7bf344ac383412b851b1b979"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_00ba4845/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10962
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_00ba4845/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17208
      sha256: "1582c377c222da5b27374f9ac55593dc578f7040be3abd6e908779cbe733d2f3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.548572, -22.237901, -64.541209, -22.233942]
---

# predio_00ba4845

Capa vectorial abt:predio_00ba4845 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_00ba4845`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_00ba4845`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_00ba4845)[^archive]
- **Fecha de archivado:** `2026-10-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.548572, -22.237901, -64.541209, -22.233942]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_00ba4845) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_00ba4845`).
[^metadata]: Metadatos de abt:predio_00ba4845 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_00ba4845/datapackage.json`).
