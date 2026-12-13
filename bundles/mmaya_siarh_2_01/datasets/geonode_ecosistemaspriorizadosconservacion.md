---
type: "Dataset"
title: "ecosistemaspriorizadosconservacion"
description: "Capa vectorial geonode:ecosistemaspriorizadosconservacion de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/metadata.json"
    title: "Metadatos de geonode:ecosistemaspriorizadosconservacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecosistemaspriorizadosconservacion"
    alt_label:
      - "geonode:ecosistemaspriorizadosconservacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35428163
      sha256: "2d141c7fd943b5c78ae20c4e8e85db7989a94a1e199ca4c99cce1b669ae3fbbf"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83276890
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17715180
      sha256: "1c9ff85bdab08c619c30298e612654ced51cd2c6a75fce4b5a31b1f3111aae97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231746, -17.059179, -68.063624, -15.95464]
---

# ecosistemaspriorizadosconservacion

Capa vectorial geonode:ecosistemaspriorizadosconservacion de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ecosistemaspriorizadosconservacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.231746, -17.059179, -68.063624, -15.95464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecosistemaspriorizadosconservacion`).
[^metadata]: Metadatos de geonode:ecosistemaspriorizadosconservacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecosistemaspriorizadosconservacion/datapackage.json`).
