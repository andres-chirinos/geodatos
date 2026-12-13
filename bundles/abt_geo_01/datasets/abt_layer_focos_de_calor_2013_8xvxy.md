---
type: "Dataset"
title: "layer_focos_de_calor_2013_8xvxy"
description: "Capa vectorial abt:layer_focos_de_calor_2013_8xvxy de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/metadata.json"
    title: "Metadatos de abt:layer_focos_de_calor_2013_8xvxy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_focos_de_calor_2013_8xvxy"
    alt_label:
      - "abt:layer_focos_de_calor_2013_8xvxy"
      - "geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2134888
      sha256: "0d7276a16a8d66785fb378c685efb6fc80ee9ac7e2bff99f900fc3cf1082108f"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36213147
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1238819
      sha256: "d0c985f6ddf0a2eead96a00801ad4d6328af048cd450e2045c33f2b9a7d90110"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.538, -22.869, -57.459, -9.758]
---

# layer_focos_de_calor_2013_8xvxy

Capa vectorial abt:layer_focos_de_calor_2013_8xvxy de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_focos_de_calor_2013_8xvxy`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63630
- **Extensión WGS84:** `[-69.538, -22.869, -57.459, -9.758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2013_8xvxy`).
[^metadata]: Metadatos de abt:layer_focos_de_calor_2013_8xvxy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2013_8xvxy/datapackage.json`).
