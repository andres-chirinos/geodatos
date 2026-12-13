---
type: "Dataset"
title: "Límite Cuenca Katari y Lago Menor del Titicaca, Bolivia (2018)"
description: "Límite del área de intervención de la Cuenca Katari y Lago Menor del Titicaca escala 1;250.000, una de las cuencas importantes en el departamento de La Paz, cumple el papel fundamental de proveer agua a la ciudad de El Alto a través de los nevados de la Cordillera Real de Los Andes y los acuíferos…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/metadata.json"
    title: "Metadatos de geonode:ckylmt_limite_a72ad611 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite Cuenca Katari y Lago Menor del Titicaca, Bolivia (2018)"
    alt_label:
      - "geonode:ckylmt_limite_a72ad611"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 387453
      sha256: "7b9d785b8e3dbe5e8476c1233a8a04d28320f9f6aad9ef5fd2e20eee5e1d6d69"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 762905
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67643
      sha256: "cb6f6ca2e58771bfdf0488c4102e5555b6e1cf54857777ffba120390e9311892"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063673, -15.954507]
---

# Límite Cuenca Katari y Lago Menor del Titicaca, Bolivia (2018)

Límite del área de intervención de la Cuenca Katari y Lago Menor del Titicaca escala 1;250.000, una de las cuencas importantes en el departamento de La Paz, cumple el papel fundamental de proveer agua a la ciudad de El Alto a través de los nevados de la Cordillera Real de Los Andes y los acuíferos de Purapurani y Viacha. La Cuenca del Katari y Lago menor del Titicaca está conformada por 24 Municipios, El Alto, Viacha, Laja, Pucarani, Puerto Pérez, Achocalla, Collana, Comanche, Colquencha, Calamarca, Batallas y Huarina, Tito Yupanqui, Tiahuanacu, San Pedro y San Pablo de Tiquina, Guaqui, San Andrés de Machaca, Jesús de Machaca, Taraco, Huatajata, Achacachi, Chua Cocani y Copacabana, municipios que son influenciados en mayor o menor grado por el lago menor del Titicaca, alcanzando una superficie de 6.352.16 km² y una población de aproximada de 1.114.034 habitantes. La cuenca presenta severos procesos de contaminación ambiental producido por cuatro fuentes principales: Contaminación de aguas residuales (domésticas e industriales), pasivos mineros, residuos sólidos y residuos ganaderos. Ante esta situación, y con la urgencia de implementar acciones que respondan a la problemática identificada, el Ministerio de Medio Ambiente y Agua en el marco del Plan Nacional de Cuenca viene implementando el Plan Director de la Cuenca Katari y lago menor del Titicaca con un enfoque integral de gestión integrada de recursos hídricos y manejo integral de cuencas. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego. Información a fecha junio del 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_limite_a72ad611`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063673, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_limite_a72ad611`).
[^metadata]: Metadatos de geonode:ckylmt_limite_a72ad611 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_limite_a72ad611/datapackage.json`).
