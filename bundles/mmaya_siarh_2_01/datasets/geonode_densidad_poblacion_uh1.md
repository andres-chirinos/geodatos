---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Densidad Población UH Nivel 1"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la Cobertura de la densidad poblacional por comunidades del INE según censo 2012. Ubicados dentro de la Cuenca del Rio Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/metadata.json"
    title: "Metadatos de geonode:densidad_poblacion_uh1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Densidad Población UH Nivel 1"
    alt_label:
      - "geonode:densidad_poblacion_uh1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 224824
      sha256: "9d55de2af3de4f8d461ec123bfbb809b7b4d52d37b719d4b58dc7d25c8788f63"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 485369
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85820
      sha256: "fa2dd3aef79aef2cffd7c185461fa6220b1b3fe4868865a3b56ad5d7596c1c63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director Cuenca Río Guadalquivir - Densidad Población UH Nivel 1

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la Cobertura de la densidad poblacional por comunidades del INE según censo 2012. Ubicados dentro de la Cuenca del Rio Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:densidad_poblacion_uh1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidad_poblacion_uh1`).
[^metadata]: Metadatos de geonode:densidad_poblacion_uh1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_poblacion_uh1/datapackage.json`).
