---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Crecimiento Urbano 2006"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación del crecimiento urbano del año 2016, en la cuenca, en el área del Plan Director de la Cuenca del Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/metadata.json"
    title: "Metadatos de geonode:urbano_2006 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Crecimiento Urbano 2006"
    alt_label:
      - "geonode:urbano_2006"
      - "geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24274
      sha256: "0dd22cfed68c1c7c1c398bb432124241661b68109f44cfe43714e863154a03ed"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54923
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36310
      sha256: "31d167fabed9987b572d201a50c946317558c3f0369f6c055e6e26f590c9cf5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.361964, -17.822179, -65.719986, -17.327077]
---

# Plan Director Cuenca Río Rocha – Crecimiento Urbano 2006

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación del crecimiento urbano del año 2016, en la cuenca, en el área del Plan Director de la Cuenca del Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:urbano_2006`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-66.361964, -17.822179, -65.719986, -17.327077]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2006`).
[^metadata]: Metadatos de geonode:urbano_2006 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2006/datapackage.json`).
