---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Clima Köppen"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante segun la clasificacion climática Köppen, en el marco del Plan Director de la Cuenca Río Mizque."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_climakoopen"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_climakoopen)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/metadata.json"
    title: "Metadatos de geonode:climakoopen en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Clima Köppen"
    alt_label:
      - "geonode:climakoopen"
      - "geodatosbolivia_mmaya_siarh_2_geonode_climakoopen"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_climakoopen/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 354906
      sha256: "b9997a1a1ce003bc22bc4430a6d70e5457c3e9e127dff84fb9dd24bc765d9e1c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_climakoopen/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 659317
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_climakoopen/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58170
      sha256: "42de92a676f79ca4e353af976c8229db1c1811ddc0e5625e1d5d5c23ca604f57"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Clima Köppen

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante segun la clasificacion climática Köppen, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:climakoopen`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_climakoopen`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_climakoopen)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_climakoopen) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_climakoopen`).
[^metadata]: Metadatos de geonode:climakoopen en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_climakoopen/datapackage.json`).
