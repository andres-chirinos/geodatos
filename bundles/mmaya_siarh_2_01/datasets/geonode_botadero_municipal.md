---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de botaderos y rellenos sanitarios en la cuenca del rio pampa Huari. Tipo de disposición Botadero, Relleno Sanitario"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/metadata.json"
    title: "Metadatos de geonode:botadero_municipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios"
    alt_label:
      - "geonode:botadero_municipal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3174
      sha256: "289b6802e3d903964873dc273ee54e093fcc21a1953da4f32d8437a0212a6a80"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2898
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18280
      sha256: "d8685584d4e295edf3173e4fa2bc8743e535d703207946a0104966915e8bc146"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.810451, -19.55625, -65.732095, -19.455843]
---

# Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de botaderos y rellenos sanitarios en la cuenca del rio pampa Huari.

Tipo de disposición 
Botadero, Relleno Sanitario

## Ficha técnica

- **Capa original:** `geonode:botadero_municipal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.810451, -19.55625, -65.732095, -19.455843]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_botadero_municipal`).
[^metadata]: Metadatos de geonode:botadero_municipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botadero_municipal/datapackage.json`).
