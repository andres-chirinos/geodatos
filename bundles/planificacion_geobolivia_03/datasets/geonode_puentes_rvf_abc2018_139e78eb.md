---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (punto) (2018)"
description: "Información geoespacial sobre la ubicación de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los pu…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/metadata.json"
    title: "Metadatos de geonode:puentes_rvf_abc2018_139e78eb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia (punto) (2018)"
    alt_label:
      - "geonode:puentes_rvf_abc2018_139e78eb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50459
      sha256: "f27d22e2dcc78bdbc251412085ded014213452809b5feb765e6b2746b78119af"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 215459
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54767
      sha256: "854a2ad8c6f47cf89de39c0f69ca2c25ff3e2f75a335559a1cb027755c44194b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321227, -22.717821, -58.431125, -10.962107]
---

# Puentes de la Red Vial Fundamental de Bolivia (punto) (2018)

Información geoespacial sobre la ubicación de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Tecnica, actualizado hasta diciembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:puentes_rvf_abc2018_139e78eb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 686
- **Extensión WGS84:** `[-69.321227, -22.717821, -58.431125, -10.962107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc2018_139e78eb`).
[^metadata]: Metadatos de geonode:puentes_rvf_abc2018_139e78eb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc2018_139e78eb/datapackage.json`).
