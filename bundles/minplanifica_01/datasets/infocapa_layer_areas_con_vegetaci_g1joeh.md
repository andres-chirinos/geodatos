---
type: "Dataset"
title: "layer_areas_con_vegetaci_g1joeh"
description: "Capa vectorial infocapa:layer_areas_con_vegetaci_g1joeh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/metadata.json"
    title: "Metadatos de infocapa:layer_areas_con_vegetaci_g1joeh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_con_vegetaci_g1joeh"
    alt_label:
      - "infocapa:layer_areas_con_vegetaci_g1joeh"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 518865
      sha256: "5061e300ac1f20656366b1636928effb3fa7746161ff78f4420400f6a505b4b7"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2450631
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 553164
      sha256: "95c685f151c2628b7959181b1e37c655fa8ec9b0797f30da6de8509819fa80eb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.335664, -17.426957, -63.128168, -17.254598]
---

# layer_areas_con_vegetaci_g1joeh

Capa vectorial infocapa:layer_areas_con_vegetaci_g1joeh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_con_vegetaci_g1joeh`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3311
- **Extensión WGS84:** `[-63.335664, -17.426957, -63.128168, -17.254598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_con_vegetaci_g1joeh`).
[^metadata]: Metadatos de infocapa:layer_areas_con_vegetaci_g1joeh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_con_vegetaci_g1joeh/datapackage.json`).
