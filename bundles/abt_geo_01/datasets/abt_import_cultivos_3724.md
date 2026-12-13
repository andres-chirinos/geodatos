---
type: "Dataset"
title: "import_cultivos_3724"
description: "Capa vectorial abt:import_cultivos_3724 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_cultivos_3724"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_cultivos_3724)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/metadata.json"
    title: "Metadatos de abt:import_cultivos_3724 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_cultivos_3724"
    alt_label:
      - "abt:import_cultivos_3724"
      - "geodatosbolivia_abt_geo_abt_import_cultivos_3724"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_cultivos_3724/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8898
      sha256: "cb1775248d916db49894a672c341cb9b6028037e8d93820856fdc72e17696b0c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_cultivos_3724/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7414
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_cultivos_3724/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19817
      sha256: "d904723f4d3a3caa5628e12d9522c8d6e61718e49a6fa34e46841c56311cbca8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.950719, -18.131299, -62.91919, -18.113185]
---

# import_cultivos_3724

Capa vectorial abt:import_cultivos_3724 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_cultivos_3724`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_cultivos_3724`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_cultivos_3724)[^archive]
- **Fecha de archivado:** `2026-09-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-62.950719, -18.131299, -62.91919, -18.113185]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_cultivos_3724) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_cultivos_3724`).
[^metadata]: Metadatos de abt:import_cultivos_3724 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_3724/datapackage.json`).
