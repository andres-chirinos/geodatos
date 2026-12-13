---
type: "Dataset"
title: "layer_unidades_hidrograficas_arpvsg"
description: "Capa vectorial infocapa:layer_unidades_hidrograficas_arpvsg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/metadata.json"
    title: "Metadatos de infocapa:layer_unidades_hidrograficas_arpvsg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_unidades_hidrograficas_arpvsg"
    alt_label:
      - "infocapa:layer_unidades_hidrograficas_arpvsg"
      - "geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65627130
      sha256: "5de2b82f80085a5f428723e9075a34e828ff8aff21bf52977a2aaaa3a38b05dc"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230281534
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11702707
      sha256: "072afae1c95e67e20321c4a24c68f4f8eec570eb66a55e94834f3040837d49f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# layer_unidades_hidrograficas_arpvsg

Capa vectorial infocapa:layer_unidades_hidrograficas_arpvsg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_unidades_hidrograficas_arpvsg`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4171
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_arpvsg`).
[^metadata]: Metadatos de infocapa:layer_unidades_hidrograficas_arpvsg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_arpvsg/datapackage.json`).
