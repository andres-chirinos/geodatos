---
type: "Dataset"
title: "layer_areas_deforestadas_2020_mvvxb"
description: "Capa vectorial abt:layer_areas_deforestadas_2020_mvvxb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/metadata.json"
    title: "Metadatos de abt:layer_areas_deforestadas_2020_mvvxb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_deforestadas_2020_mvvxb"
    alt_label:
      - "abt:layer_areas_deforestadas_2020_mvvxb"
      - "geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17835127
      sha256: "4a8e8ff09dff6b98333f5631b5d30eee47bab3f9f92de7bc89041d74097b7497"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50279817
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3319853
      sha256: "48c2d8741fcb17cc12e8db5f28b1545416e46acdcbdf9ea7687af1aeb2f3a54b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.562102, -22.720322, -57.595462, -9.788136]
---

# layer_areas_deforestadas_2020_mvvxb

Capa vectorial abt:layer_areas_deforestadas_2020_mvvxb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_deforestadas_2020_mvvxb`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6707
- **Extensión WGS84:** `[-69.562102, -22.720322, -57.595462, -9.788136]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2020_mvvxb`).
[^metadata]: Metadatos de abt:layer_areas_deforestadas_2020_mvvxb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2020_mvvxb/datapackage.json`).
