---
type: "Dataset"
title: "layer_red_de_caminos_abt_vmkb2i"
description: "Capa vectorial abt:layer_red_de_caminos_abt_vmkb2i de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/metadata.json"
    title: "Metadatos de abt:layer_red_de_caminos_abt_vmkb2i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_red_de_caminos_abt_vmkb2i"
    alt_label:
      - "abt:layer_red_de_caminos_abt_vmkb2i"
      - "geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31982513
      sha256: "a84be40c7897137667af7bbbcba7aa285b381814d1de8ee5286edd525cf5665c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 132130640
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14001489
      sha256: "9191c3f7c8f5be9f56f09ed1421508ecb40e543922d03ae2893cdf10d26bf79b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572049, -22.868389, -57.484357, -9.825304]
---

# layer_red_de_caminos_abt_vmkb2i

Capa vectorial abt:layer_red_de_caminos_abt_vmkb2i de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_red_de_caminos_abt_vmkb2i`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 171708
- **Extensión WGS84:** `[-69.572049, -22.868389, -57.484357, -9.825304]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_red_de_caminos_abt_vmkb2i`).
[^metadata]: Metadatos de abt:layer_red_de_caminos_abt_vmkb2i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_red_de_caminos_abt_vmkb2i/datapackage.json`).
