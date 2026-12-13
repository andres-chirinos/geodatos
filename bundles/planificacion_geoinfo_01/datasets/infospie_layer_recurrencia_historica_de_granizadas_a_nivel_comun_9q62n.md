---
type: "Dataset"
title: "Recurrencia histórica de granizadas a nivel comunidades 2002-2023"
description: "La presente información muestra la recurrencia de granizadas suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia histórica de granizadas a nivel comunidades 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 230602
      sha256: "93cda34668757314377f61279a533a13d1bc34f2ef00b05deabf55da860f3042"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 638774
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113232
      sha256: "7b7830495f4d17e95a033b87dc2f548e020fdab7bba5868c1cdad2de872a0b57"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321136, -22.30426, -63.497223, -11.849344]
---

# Recurrencia histórica de granizadas a nivel comunidades 2002-2023

La presente información muestra la recurrencia de granizadas suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y Análisis de Necesidades (EDAN) que generan las Unidades de Gestión de Riesgo (UGR) municipales.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 206
- **Extensión WGS84:** `[-69.321136, -22.30426, -63.497223, -11.849344]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_granizada_1e04776d8bdd`).
[^metadata]: Metadatos de infospie:layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_granizadas_a_nivel_comun_9q62n/datapackage.json`).
