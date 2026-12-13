---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha -Curvas de Nivel Cada 20M"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra las curvas de nivel cada 20 metros y la informacion relevante, en el marco del Plan Director Cuenca Rio Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/metadata.json"
    title: "Metadatos de geonode:cada20_metros en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha -Curvas de Nivel Cada 20M"
    alt_label:
      - "geonode:cada20_metros"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60005721
      sha256: "ead0b6b37b8139009cc2997452360e8854c8916460609d2c51b546623c1f329b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 119064132
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 12488033
      sha256: "6993d8939b8cbc8c79a50d4f210d4b503b0e1c586151dc060f41848ab8aba91c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.53568, -17.869952, -65.581362, -17.231986]
---

# Plan Director Cuenca Río Rocha -Curvas de Nivel Cada 20M

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra las curvas de nivel cada 20 metros y la informacion relevante, en el marco del Plan Director Cuenca Rio Rocha.

## Ficha técnica

- **Capa original:** `geonode:cada20_metros`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 16157
- **Extensión WGS84:** `[-66.53568, -17.869952, -65.581362, -17.231986]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cada20_metros`).
[^metadata]: Metadatos de geonode:cada20_metros en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cada20_metros/datapackage.json`).
