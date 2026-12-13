---
type: "Dataset"
title: "import_export_rodal_6268"
description: "Capa vectorial abt:import_export_rodal_6268 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6268"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_export_rodal_6268)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/metadata.json"
    title: "Metadatos de abt:import_export_rodal_6268 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_export_rodal_6268"
    alt_label:
      - "abt:import_export_rodal_6268"
      - "geodatosbolivia_abt_geo_abt_import_export_rodal_6268"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_export_rodal_6268/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6804
      sha256: "15455f4c2b45a76ea97d62ceb64f33e913d4fea742e7f622c279fea4b5585b5b"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_export_rodal_6268/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1412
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.61007, -17.855538, -65.608868, -17.854391]
---

# import_export_rodal_6268

Capa vectorial abt:import_export_rodal_6268 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_export_rodal_6268`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_export_rodal_6268`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6268)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.61007, -17.855538, -65.608868, -17.854391]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_export_rodal_6268) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6268`).
[^metadata]: Metadatos de abt:import_export_rodal_6268 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6268/datapackage.json`).
