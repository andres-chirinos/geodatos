---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Ductos"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la distribución espacial de ductos en el marco del Plan Director de la cuenca Río Grande"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ductos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ductos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/metadata.json"
    title: "Metadatos de geonode:ductos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Ductos"
    alt_label:
      - "geonode:ductos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ductos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ductos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59708
      sha256: "f03b4ab5df5871054eca0da3bd52f2986d026dff44e417e65ca44196a6358299"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ductos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 145214
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ductos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47801
      sha256: "887d837155395f3bf757415731c4acd89af7bd7d70d5ef7ab900a7ea3d323fa9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.890263, -20.027227, -62.625072, -16.724198]
---

# Plan Director Cuenca Rio Grande - Ductos

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la distribución espacial de ductos en el marco del Plan Director de la cuenca Río Grande

## Ficha técnica

- **Capa original:** `geonode:ductos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ductos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ductos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-66.890263, -20.027227, -62.625072, -16.724198]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ductos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ductos`).
[^metadata]: Metadatos de geonode:ductos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos/datapackage.json`).
