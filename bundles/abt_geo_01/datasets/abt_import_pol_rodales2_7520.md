---
type: "Dataset"
title: "import_pol_rodales2_7520"
description: "Capa vectorial abt:import_pol_rodales2_7520 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/metadata.json"
    title: "Metadatos de abt:import_pol_rodales2_7520 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pol_rodales2_7520"
    alt_label:
      - "abt:import_pol_rodales2_7520"
      - "geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7139
      sha256: "4761d974424b2b304ab86501a140aa40b44fad980d0e356689244ea4e0d505a3"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5249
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.609747, -17.810756, -65.607138, -17.806494]
---

# import_pol_rodales2_7520

Capa vectorial abt:import_pol_rodales2_7520 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pol_rodales2_7520`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.609747, -17.810756, -65.607138, -17.806494]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_rodales2_7520`).
[^metadata]: Metadatos de abt:import_pol_rodales2_7520 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_rodales2_7520/datapackage.json`).
