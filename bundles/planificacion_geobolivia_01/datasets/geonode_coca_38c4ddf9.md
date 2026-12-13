---
type: "Dataset"
title: "Producción de Coca en el Departamento de La Paz"
description: "La producción de coca está distribuida en las zonas de la Amazonia y los Yungas Chapare. La mayor producción de este cultivo se ubica en la zona de los Yungas Chapare, al sur este. Los municipios de La Asunta, Chulumani, Coripata, Caranavi, Coroico e Irupana representan a los municipios con mayor p…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/metadata.json"
    title: "Metadatos de geonode:coca_38c4ddf9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Coca en el Departamento de La Paz"
    alt_label:
      - "geonode:coca_38c4ddf9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 645086
      sha256: "08f5a1b6d30a7bb1d5e32fe75e4ab337cd9eda4ae783b0b20bdc56e496cb34e8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1817152
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 152856
      sha256: "042cfc3fe5f1079296ecebe0884652529683e1db18b35a05b7a1217774d7f890"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.375545, -66.732113, -13.949214]
---

# Producción de Coca en el Departamento de La Paz

La producción de coca está distribuida en las zonas de la Amazonia y los Yungas Chapare. La mayor producción de este cultivo se ubica en la zona de los Yungas Chapare, al sur este. Los municipios de La Asunta, Chulumani, Coripata, Caranavi, Coroico e Irupana representan a los municipios con mayor producción de coca, con 85,01 % del total. El municipio de La Asunta es el principal productor de este cultivo, siendo el 28% de la producción del departamento. El Municipio de Apolo no es una zona tradicional en la producción de coca, no obstante tiene una producción de 72,04 (t) lo que representa que tiene áreas territoriales posibles a uso en este cultivo.

## Ficha técnica

- **Capa original:** `geonode:coca_38c4ddf9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-69.211963, -17.375545, -66.732113, -13.949214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coca_38c4ddf9`).
[^metadata]: Metadatos de geonode:coca_38c4ddf9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coca_38c4ddf9/datapackage.json`).
