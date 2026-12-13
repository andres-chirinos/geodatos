---
type: "Dataset"
title: "layer_establecimientos_de_salud_2012_hybu8"
description: "Capa vectorial iniaf:layer_establecimientos_de_salud_2012_hybu8 de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/metadata.json"
    title: "Metadatos de iniaf:layer_establecimientos_de_salud_2012_hybu8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_establecimientos_de_salud_2012_hybu8"
    alt_label:
      - "iniaf:layer_establecimientos_de_salud_2012_hybu8"
      - "geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 111408
      sha256: "280b88ce1a2c92977bcd45e5b0f64fa80f0ab128e2209b14b0157baefdbb6948"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 834209
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83072
      sha256: "8d7d9bc56f1405cefcb0a187117b3a06eeeb994b31818ca4013292abb86f3b08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567, -22.845, -57.710361, -10.014602]
---

# layer_establecimientos_de_salud_2012_hybu8

Capa vectorial iniaf:layer_establecimientos_de_salud_2012_hybu8 de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:layer_establecimientos_de_salud_2012_hybu8`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2810
- **Extensión WGS84:** `[-69.567, -22.845, -57.710361, -10.014602]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_establecimientos_de_salud_2012_hybu8`).
[^metadata]: Metadatos de iniaf:layer_establecimientos_de_salud_2012_hybu8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_establecimientos_de_salud_2012_hybu8/datapackage.json`).
