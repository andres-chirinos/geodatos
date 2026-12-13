---
type: "Dataset"
title: "layer_servicio_de_ag_11he2g"
description: "Capa vectorial infocapa:layer_servicio_de_ag_11he2g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/metadata.json"
    title: "Metadatos de infocapa:layer_servicio_de_ag_11he2g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_servicio_de_ag_11he2g"
    alt_label:
      - "infocapa:layer_servicio_de_ag_11he2g"
      - "geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4273
      sha256: "d460a4ffe17a83274ca00302ba551272e4247d952322bd447ffec2e66896658f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2667
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18837
      sha256: "31ff6bdb10ccdcc7a4f03f6b8d99e0a1c779f7d3fda7e9a4a76eaa2472528d68"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.282736, -17.363932, -63.217953, -17.302079]
---

# layer_servicio_de_ag_11he2g

Capa vectorial infocapa:layer_servicio_de_ag_11he2g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_servicio_de_ag_11he2g`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.282736, -17.363932, -63.217953, -17.302079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_servicio_de_ag_11he2g`).
[^metadata]: Metadatos de infocapa:layer_servicio_de_ag_11he2g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_servicio_de_ag_11he2g/datapackage.json`).
