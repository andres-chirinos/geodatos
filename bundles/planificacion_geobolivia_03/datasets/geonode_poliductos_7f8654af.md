---
type: "Dataset"
title: "Poliductos en Bolivia (2002)"
description: "Información geoespacial de las redes de tuberías destinados al transporte de hidrocarburos o productos terminados en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/metadata.json"
    title: "Metadatos de geonode:poliductos_7f8654af en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Poliductos en Bolivia (2002)"
    alt_label:
      - "geonode:poliductos_7f8654af"
      - "geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9945
      sha256: "ff3e1dae3ed007bd782aaed4fd6c563255e587e6d5d6b0fcb6641cf55cdba096"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16278
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24029
      sha256: "739e2dedce6cd5954dc7621fef32decc711fd04e2dceb0bacb314a95a3a8a645"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.212125, -21.561226, -62.924851, -16.577161]
---

# Poliductos en Bolivia (2002)

Información geoespacial de las redes de tuberías destinados al transporte de hidrocarburos o productos terminados en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:poliductos_7f8654af`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.212125, -21.561226, -62.924851, -16.577161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poliductos_7f8654af`).
[^metadata]: Metadatos de geonode:poliductos_7f8654af en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poliductos_7f8654af/datapackage.json`).
