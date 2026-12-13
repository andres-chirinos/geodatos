---
type: "Dataset"
title: "predio_3d917dd7"
description: "Capa vectorial abt:predio_3d917dd7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3d917dd7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3d917dd7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/metadata.json"
    title: "Metadatos de abt:predio_3d917dd7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_3d917dd7"
    alt_label:
      - "abt:predio_3d917dd7"
      - "geodatosbolivia_abt_geo_abt_predio_3d917dd7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3d917dd7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3964
      sha256: "e938b708864872f8fff096244dcd0eb4ed315d51ae613796988eaafc10881787"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3d917dd7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 876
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.810192, -17.164899, -64.791193, -17.161761]
---

# predio_3d917dd7

Capa vectorial abt:predio_3d917dd7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_3d917dd7`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_3d917dd7`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3d917dd7)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.810192, -17.164899, -64.791193, -17.161761]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3d917dd7) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3d917dd7`).
[^metadata]: Metadatos de abt:predio_3d917dd7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d917dd7/datapackage.json`).
