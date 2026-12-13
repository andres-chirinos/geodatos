---
type: "Dataset"
title: "layer_presencia_de_carbono_i3a7g"
description: "Capa vectorial infocapa:layer_presencia_de_carbono_i3a7g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/metadata.json"
    title: "Metadatos de infocapa:layer_presencia_de_carbono_i3a7g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_presencia_de_carbono_i3a7g"
    alt_label:
      - "infocapa:layer_presencia_de_carbono_i3a7g"
      - "geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17111329
      sha256: "90c039b291d022c475dd86a4ad8ce7133d4074d0f1efa21c492770f5cfb0a0fd"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 72012508
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8610649
      sha256: "cfe67543ec5637f44fe457061a798e7a59cc2c537bb0dc4e5c292510433369fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643962, -22.8917, -57.454434, -9.6735]
---

# layer_presencia_de_carbono_i3a7g

Capa vectorial infocapa:layer_presencia_de_carbono_i3a7g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_presencia_de_carbono_i3a7g`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5487
- **Extensión WGS84:** `[-69.643962, -22.8917, -57.454434, -9.6735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_carbono_i3a7g`).
[^metadata]: Metadatos de infocapa:layer_presencia_de_carbono_i3a7g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_carbono_i3a7g/datapackage.json`).
