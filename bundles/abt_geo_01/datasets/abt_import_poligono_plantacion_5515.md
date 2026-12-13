---
type: "Dataset"
title: "import_poligono_plantacion_5515"
description: "Capa vectorial abt:import_poligono_plantacion_5515 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/metadata.json"
    title: "Metadatos de abt:import_poligono_plantacion_5515 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_poligono_plantacion_5515"
    alt_label:
      - "abt:import_poligono_plantacion_5515"
      - "geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7317
      sha256: "d3f12e1709575a9cf412dbae4425a2b74ab99f1b3cbcb39bb65f22e953456418"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2985
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.178428, -16.845301, -65.174964, -16.843111]
---

# import_poligono_plantacion_5515

Capa vectorial abt:import_poligono_plantacion_5515 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_poligono_plantacion_5515`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.178428, -16.845301, -65.174964, -16.843111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligono_plantacion_5515`).
[^metadata]: Metadatos de abt:import_poligono_plantacion_5515 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_plantacion_5515/datapackage.json`).
