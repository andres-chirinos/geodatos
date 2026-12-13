---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Potencialidades Productivas"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la Cobertura de potencialidades productivas de la cuenca del rio Guadalquivir, extractada del Atlas de Potencialidades Productivas de Bolivia, departamento de Tarij., publicado el año 2015 por el Ministerio de Desarrollo Productivo y Eco…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/metadata.json"
    title: "Metadatos de geonode:potencialidades_productivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Potencialidades Productivas"
    alt_label:
      - "geonode:potencialidades_productivas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2939055
      sha256: "3c719244a23795738e1326b78a1774874ea7445b3e37ba56fb255f997e72b7f7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9377780
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1385320
      sha256: "21fff57fb66af85c3d6f53ef89d7d1177d4795002f92a199ccc410194d691257"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director Cuenca Río Guadalquivir - Potencialidades Productivas

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la  Cobertura de potencialidades productivas de la cuenca del rio Guadalquivir, extractada del Atlas de Potencialidades Productivas de Bolivia, departamento de Tarij., publicado el año 2015 por el Ministerio de Desarrollo Productivo y Economía Plural.

## Ficha técnica

- **Capa original:** `geonode:potencialidades_productivas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_potencialidades_productivas`).
[^metadata]: Metadatos de geonode:potencialidades_productivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencialidades_productivas/datapackage.json`).
